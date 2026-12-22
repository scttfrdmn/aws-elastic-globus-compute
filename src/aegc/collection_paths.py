"""Paths on aws-elastic-gcs S3 mapped collections rooted at the gateway's `/`."""

from __future__ import annotations

from aegc.infra.iam import split_s3_uri


def s3_uri_to_collection_path(uri: str) -> str:
    """Return the absolute Transfer path, preserving literal key characters and trailing slashes."""
    bucket, key = split_s3_uri(uri)
    path = f"/{bucket}" if key is None else f"/{bucket}/{key}"
    # A filesystem client can collapse these, changing which S3 object is addressed.
    if "//" in path or any(part in {".", ".."} for part in path.split("/")):
        raise ValueError(f"no unambiguous collection path for {uri!r}")
    return path


def collection_path_to_s3_uri(path: str) -> str:
    """Return the worker's S3 URI, without accessing the collection or changing any grants."""
    if not path.startswith("/"):
        raise ValueError(f"expected an absolute collection path: {path!r}")
    uri = f"s3://{path[1:]}"
    s3_uri_to_collection_path(uri)  # require a bucket and an unambiguous round trip
    return uri
