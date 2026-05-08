#!/bin/bash
# shfmt -w
TSURUGI_PROTO=${HOME}/git/tsurugi-udf/proto
BASE_DIR="${HOME}/grpc"
python3 -m grpc_tools.protoc \
	-Iproto  \
	--python_out=proto \
	--grpc_python_out=proto \
	proto/well.proto 
udf-plugin-builder --proto proto/well.proto  \
	-I proto \
	--grpc-endpoint "dns:///localhost:40006" \
	--clean --debug --output-dir "${BASE_DIR}"
#rm -r tmp
#--grpc-server-endpoint "dns:///localhost:40006" \
