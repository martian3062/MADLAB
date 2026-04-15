import duckdb
import polars as pl


def scan_price_data(parquet_glob: str) -> pl.LazyFrame:
    return pl.scan_parquet(parquet_glob)


def rank_factor(
    frame: pl.LazyFrame,
    factor_column: str,
    date_column: str = "date",
) -> pl.LazyFrame:
    return frame.with_columns(
        pl.col(factor_column)
        .rank(method="dense", descending=True)
        .over(date_column)
        .alias(f"{factor_column}_rank")
    )


def query_with_duckdb(parquet_glob: str, sql: str) -> pl.DataFrame:
    connection = duckdb.connect()
    connection.execute(
        "create or replace view factor_panel as select * from read_parquet(?)",
        [parquet_glob],
    )
    return connection.execute(sql).pl()

