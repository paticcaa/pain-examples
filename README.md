# Pain C++ example

用 Bazel 从 [paticcaa/bazel-registry](https://github.com/paticcaa/bazel-registry) 获取 Pain 源码，随应用编译 SDK。示例使用 Linux x86-64（AVX2）、GCC 13 和 Bazel 8.8.2。

```bash
git clone https://github.com/paticcaa/pain-examples.git
cd pain-examples
bazel build //:open_stream
```

运行前，准备好 [Pain 集群和 Pool](https://paticcaa.github.io/pain/cn/quickstart/)。将示例中的 Yama 地址和 `streams` 换成实际值，选择一个尚未使用的绝对路径。

```bash
bazel run //:open_stream -- create 127.0.0.1:8201 streams /hello
bazel run //:open_stream -- open   127.0.0.1:8201 streams /hello
```

`create` 创建空 Stream，路径已存在时会失败。`open` 以只读方式打开它。

## 接入自己的应用

1. 按 [`.bazelrc`](.bazelrc) 配置注册表和 C++23。
2. 在 [`MODULE.bazel`](MODULE.bazel) 中声明 `pain` 依赖。
3. 将 `@pain//src/pain:pain_core` 加入 [`deps`](BUILD.bazel)，在 [C++ 源码](open_stream.cc) 中包含 `<pain/pain.h>`。

## English

The application builds the C++ SDK from source using Bazel 8.8.2 on Linux x86-64 with AVX2. In the commands above, use your Yama endpoint, a ready pool and a new path. `create` creates an empty stream and `open` reopens it read-only.

[中文 API 参考](https://paticcaa.github.io/pain/cn/sdk/cpp/api/) · [C++ API reference](https://paticcaa.github.io/pain/en/sdk/cpp/api/)
