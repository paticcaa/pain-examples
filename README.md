# Pain C++ examples

[open_stream.cc](cpp/open_stream.cc) uses the Pain C++ SDK to create a stream and reopen it read-only.

[简体中文](README_cn.md) · [C++ API](https://paticcaa.github.io/pain/en/sdk/cpp/api/)

## Build

Use Linux x86-64 with AVX2, GCC 13 or newer, CMake 3.25+, Ninja and [vcpkg](https://github.com/microsoft/vcpkg). The first build needs network access and uses flex and bison to build Thrift. See the [CI workflow](.github/workflows/linux.yml) for the Ubuntu build tools.

Clone just this repository and run these commands from its root.

```bash
export VCPKG_ROOT="${VCPKG_ROOT:-$HOME/vcpkg}"

cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_TOOLCHAIN_FILE="$VCPKG_ROOT/scripts/buildsystems/vcpkg.cmake"
cmake --build build
```

The [manifest](vcpkg.json) depends only on `pain`. The [vcpkg configuration](vcpkg-configuration.json) registers the bundled `ports` directory as an overlay. Until the first SDK release, [`ports/pain`](ports/pain/portfile.cmake) downloads a [pinned Pain commit](https://github.com/paticcaa/pain/commit/811d204cadf065109b3d226c8867010df7d3dcaa), verifies its SHA512 digest and builds only the SDK. The project registry supplies `opentelemetry-cpp` and `uuid-v4`. The remaining dependencies come from Microsoft.

In your own project, link `pain::pain` as in [CMakeLists.txt](CMakeLists.txt) and include `<pain/pain.h>` in your source. The target supplies C++23, AVX2 and the link dependencies.

```cmake
find_package(pain CONFIG REQUIRED)
target_link_libraries(open_stream PRIVATE pain::pain)
```

## Connect to a cluster

Copy the Yama endpoint from Rinne, or run `pctl --json cluster show dev` on the management host and read `data.endpoint`. Substitute your endpoint and a ready pool for the values below. Choose a new absolute path.

```bash
./build/open_stream create 127.0.0.1:8201 streams /hello
./build/open_stream open   127.0.0.1:8201 streams /hello
```

`create` creates an empty stream and fails if the path already exists. `open` opens the existing stream read-only. On success the two commands print the following lines.

```text
created streams /hello
opened streams /hello
```

The client needs network access to Yama and the Asura addresses it returns. To start a local cluster and create a pool, follow the [quickstart](https://paticcaa.github.io/pain/en/quickstart/).
