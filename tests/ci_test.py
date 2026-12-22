import os
import os.path
import base64
import platform
import sys

from pytest import mark

from wand.image import Image


@mark.skipif(not os.getenv("TRAVIS_PYTHON_VERSION"),
             reason="Runs only in Travis CI")
def test_ci_python_selector_matches_runtime():
    """Checks whether the CI Python selector matches the runtime."""
    runtime = platform.python_implementation()
    ci_selector = os.getenv("TRAVIS_PYTHON_VERSION")
    if ci_selector == "pypy3":
        ci_runtime = "pypy"
        ci_version = (3,)
    else:
        ci_runtime = "cpython"
        ci_version = tuple(map(int, ci_selector.split(".")))
    assert runtime.lower() == ci_runtime
    assert sys.version_info[:len(ci_version)] == ci_version


@mark.skipif(not os.getenv("TRAVIS_CPU_ARCH"),
             reason="Runs only in Travis CI")
def test_ci_cpu_arch_matches_runtime():
    """Checks whether the CI architecture selector matches the runtime."""
    ci_arch = os.getenv("TRAVIS_CPU_ARCH")
    runtime_arch = platform.machine().lower()
    arch_aliases = {
        "amd64": {"amd64", "x86_64"},
        "arm64": {"aarch64", "arm64"},
        "s390x": {"s390x"},
    }
    assert runtime_arch in arch_aliases[ci_arch]


@mark.skipif(not os.getenv("TRAVIS_CPU_ARCH"),
             reason="Runs only in Travis CI")
def test_decoded_metadata(fx_asset):
    """Decoded metadata file matching the payload."""
    fpath = str(fx_asset.joinpath('bird.png'))
    with Image(filename=fpath) as orig:
        savefile, raw_encoded = \
              orig.metadata.get("name"), orig.metadata.get("image")
        imageDecoded = base64.b64decode(raw_encoded).decode()

        with open(savefile, "w") as f:
            f.write(imageDecoded)

        assert os.path.exists(savefile)
        with open(savefile) as f:
            assert f.read() == imageDecoded


@mark.skipif(not os.getenv("TRAVIS_PYTHON_VERSION"),
             reason="Runs only in Travis CI")
def test_ci_environment_is_complete():
    """Checks whether Travis supplies the architecture selector."""
    assert os.getenv("TRAVIS_CPU_ARCH")
