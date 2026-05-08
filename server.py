#!/usr/bin/env python3

from concurrent import futures
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "proto"))

import grpc
from google.protobuf.wrappers_pb2 import Int32Value

import well_pb2_grpc


class WellKnownServicer(well_pb2_grpc.WellKnownServicer):
    def Int32ValueIncrement(self, request, context):
        print(
            f"[server] WellKnown.Int32ValueIncrement request: value={request.value}",
            flush=True,
        )

        response = Int32Value(value=request.value + 1)

        print(
            f"[server] WellKnown.Int32ValueIncrement response: value={response.value}",
            flush=True,
        )
        return response


def serve() -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=4))

    well_pb2_grpc.add_WellKnownServicer_to_server(
        WellKnownServicer(),
        server,
    )

    listen_addr = "127.0.0.1:40006"
    bound_port = server.add_insecure_port(listen_addr)
    if bound_port == 0:
        raise RuntimeError(f"failed to bind gRPC server to {listen_addr}")

    server.start()
    print(f"[server] listening on {listen_addr}", flush=True)
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
