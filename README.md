# Pain C++ 示例

在独立的 C++ 程序中使用 [Pain](https://github.com/paticcaa/pain) 的原生 SDK，创建一条 Stream，再以只读方式打开它。SDK 随应用从源码编译，无需安装 SDK 包。

[English](#english) · [示例源码](cpp/open_stream.cc) · [C++ API](https://paticcaa.github.io/pain/cn/sdk/cpp/api/)

## 获取源码

使用支持 AVX2 的 Linux x86-64 主机，按 [Pain 构建说明](https://github.com/paticcaa/pain/blob/8fde0645688d155581d62b138b57c75c06e329c8/README.md#system-requirements) 准备依赖。示例使用 Bazel 8.8.2、GCC 13、C++23 和 Python 3。首次构建需要联网。

```bash
git clone --recurse-submodules https://github.com/paticcaa/pain-examples.git
cd pain-examples
```

已克隆的仓库可以运行 `git submodule update --init pain` 补齐或同步固定版本的 Pain。构建缓存默认放在 `~/.cache/pain`，也可以用 `PAIN_BAZEL_CACHE_DIR` 指定目录。

## 连接已有集群

从 Rinne 复制 Yama 接入地址，或在管理机执行 `pctl --json cluster show dev`，读取 `data.endpoint`。把下方地址和 `streams` 换成实际接入地址和已就绪的 Pool 名称。选择一个尚未使用的绝对路径。

```bash
./z.py run create 127.0.0.1:8201 streams /hello
./z.py run open   127.0.0.1:8201 streams /hello
```

`create` 创建空 Stream，路径已存在时会失败。`open` 只读打开已有路径。成功时分别输出以下两行。

```text
created streams /hello
opened streams /hello
```

只需编译时运行 `./z.py build`。运行示例的主机需要能访问 Yama 及其返回的 Asura 地址。

## 没有集群时试跑

```bash
./z.py test
```

这条命令还会编译 Pain 核心服务和 pctl。它使用临时目录，在 `127.0.0.1` 上部署测试集群，创建 `streams` 池并运行上述两次操作。测试结束后会停止测试集群并清理临时目录。

## 如何接入自己的代码

1. 将应用放在 [`cpp/`](cpp) 中，在 [`BUILD.bazel`](cpp/BUILD.bazel) 的目标里声明 `deps = ["@@//src/pain:pain_core"]`。
2. 包含 `<pain/pain.h>`。依次调用 `FileSystem::create`、`open_pool` 和 `Pool::open`。每一步先检查 `status.ok()`，再用 `std::unique_ptr` 接管句柄。
3. [`z.py`](z.py) 在 `pain/` 中启动 Bazel，用 `--inject_repository` 将 `cpp/` 注册为 `@pain_examples`。添加新目标后，将启动脚本中的 `@pain_examples//:open_stream` 换成相应目标。

这里 **Pain 是 Bazel 根模块**。`@@//` 指向这个根模块，所以构建沿用 Pain 原有的注册表、编译参数和补丁。Git 子模块锁定 [Pain 提交 `8fde064`](https://github.com/paticcaa/pain/commit/8fde0645688d155581d62b138b57c75c06e329c8)。这套方法适合让 Pain 管理构建的项目，应用已有的根 `MODULE.bazel` 不参与依赖解析。

## English

Build the native SDK from source on Linux x86-64 with AVX2. Follow the [build prerequisites](https://github.com/paticcaa/pain/blob/8fde0645688d155581d62b138b57c75c06e329c8/README.md#system-requirements) and clone this repository with `--recurse-submodules`.

- Run `./z.py build` to compile the standalone [C++ client](cpp/open_stream.cc).
- Run `./z.py test` to build the services and pctl, start a temporary loopback cluster, create a stream and reopen it read-only. The test stops the cluster on exit.
- For an existing cluster, run `./z.py run create ENDPOINT POOL /hello` with a new path in a ready pool. Use `./z.py run open ENDPOINT POOL /hello` to reopen it.

The pinned Pain checkout is the Bazel root. The launcher registers `cpp/` as `@pain_examples` using `--inject_repository`. The client includes `<pain/pain.h>` and depends on the original `@@//src/pain:pain_core` target. This preserves Pain's registry, overrides and build settings. See the [C++ API reference](https://paticcaa.github.io/pain/en/sdk/cpp/api/).
