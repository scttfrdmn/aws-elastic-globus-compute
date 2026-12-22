import pytest

from aegc.collection_paths import collection_path_to_s3_uri, s3_uri_to_collection_path


@pytest.mark.parametrize(
    ("path", "uri"),
    [
        ("/sensor-data", "s3://sensor-data"),
        ("/sensor-data/", "s3://sensor-data/"),
        ("/sensor-data/raw/2026/", "s3://sensor-data/raw/2026/"),
        ("/sensor-data/raw/day 1+%20#µ.csv", "s3://sensor-data/raw/day 1+%20#µ.csv"),
    ],
)
def test_root_mapped_collection_round_trip(path, uri):
    assert collection_path_to_s3_uri(path) == uri
    assert s3_uri_to_collection_path(uri) == path


@pytest.mark.parametrize("path", ["", "/", "sensor-data/key", "//sensor-data/key"])
def test_requires_an_absolute_collection_path_with_a_bucket(path):
    with pytest.raises(ValueError):
        collection_path_to_s3_uri(path)


@pytest.mark.parametrize("uri", ["https://sensor-data/key", "s3://", "s3:///key"])
def test_requires_an_s3_uri_with_a_bucket(uri):
    with pytest.raises(ValueError):
        s3_uri_to_collection_path(uri)


@pytest.mark.parametrize("suffix", ["a/../b", "./b", "a//b", "/leading"])
def test_no_silent_filesystem_normalization(suffix):
    with pytest.raises(ValueError):
        collection_path_to_s3_uri(f"/sensor-data/{suffix}")
    with pytest.raises(ValueError):
        s3_uri_to_collection_path(f"s3://sensor-data/{suffix}")
