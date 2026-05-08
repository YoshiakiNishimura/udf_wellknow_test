DROP TABLE IF EXISTS t;
CREATE TABLE t (
  int32_value INT
);
INSERT INTO t VALUES (
  3
);
select Int32ValueIncrement(int32_value) from t;
