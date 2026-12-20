# Pain C++ 示例

[open_stream.cc](cpp/open_stream.cc) 用 Pain C++ SDK 创建一条 Stream，再以只读方式打开它。

[English](README.md) · [C++ API](https://paticcaa.github.io/pain/cn/sdk/cpp/api/)

## 构建

准备支持 AVX2 的 Linux x86-64 主机、GCC 13 或更新版本、CMake 3.25+、Ninja 和 [vcpkg](https://github.com/microsoft/vcpkg)。首次构建需要联网，编译 Thrift 还需安装 flex 和 bison。Ubuntu 依赖清单见 [CI 配置](.github/workflows/linux.yml)。

只需克隆本仓库。在仓库根目录执行以下命令。

```bash
export VCPKG_ROOT="${VCPKG_ROOT:-$HOME/vcpkg}"

cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_TOOLCHAIN_FILE="$VCPKG_ROOT/scripts/buildsystems/vcpkg.cmake"
cmake --build build
```

[`vcpkg.json`](vcpkg.json) 只声明 `pain`。[`vcpkg-configuration.json`](vcpkg-configuration.json) 把仓库内的 `ports` 注册为 overlay。SDK 正式发版前，[`ports/pain`](ports/pain/portfile.cmake) 自动下载 [Pain 的固定提交](https://github.com/paticcaa/pain/commit/cef62a9eaceadc041f8d2f8e72aa2f7913e04cec)，校验 SHA512 并仅构建 SDK。项目 registry 提供 `opentelemetry-cpp` 和 `uuid-v4`，其余依赖由微软官方 registry 提供。

自己的 CMake 项目可以像 [CMakeLists.txt](CMakeLists.txt) 一样链接 `pain::pain`，然后在源码中包含 `<pain/pain.h>`。目标会传递 C++23、AVX2 和所需的依赖。

```cmake
find_package(pain CONFIG REQUIRED)
target_link_libraries(open_stream PRIVATE pain::pain)
```

## 连接已有集群

从 Rinne 复制 Yama 接入地址，或在管理机执行 `pctl --json cluster show dev`，读取 `data.endpoint`。把下方地址和 `streams` 换成实际接入地址和已就绪的 Pool 名称。选择一个尚未使用的绝对路径。

```bash
./build/open_stream create 127.0.0.1:8201 streams /hello
./build/open_stream open   127.0.0.1:8201 streams /hello
```

`create` 创建空 Stream，路径已存在时会失败。`open` 只读打开已有路径。成功时分别输出以下两行。

```text
created streams /hello
opened streams /hello
```

运行示例的主机需要能访问 Yama 及其返回的 Asura 地址。没有集群时，请先按[快速开始](https://paticcaa.github.io/pain/cn/quickstart/)部署本地集群并创建 Pool。
