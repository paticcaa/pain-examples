#include <fcntl.h>
#include <pain/pain.h>
#include <iostream>
#include <memory>
#include <string_view>

int main(int argc, char* argv[]) {
    if (argc != 5 || (std::string_view(argv[1]) != "create" && std::string_view(argv[1]) != "open")) {
        std::cerr << "Usage: open_stream <create|open> <yama-endpoint> <pool> <absolute-path>\n";
        return 2;
    }
    const bool create = std::string_view(argv[1]) == "create";
    const char* endpoint = argv[2];
    const char* pool_name = argv[3];
    const char* path = argv[4];

    pain::FileSystem* fs = nullptr;
    auto status = pain::FileSystem::create(endpoint, &fs);
    if (!status.ok()) {
        std::cerr << "FileSystem::create failed: " << status.error_str() << '\n';
        return 1;
    }
    std::unique_ptr<pain::FileSystem> fs_guard(fs);

    pain::Pool* pool = nullptr;
    status = fs->open_pool(pool_name, &pool);
    if (!status.ok()) {
        std::cerr << "open_pool failed: " << status.error_str() << '\n';
        return 1;
    }
    std::unique_ptr<pain::Pool> pool_guard(pool);

    pain::FileStream* stream = nullptr;
    status = pool->open(path, create ? O_CREAT | O_WRONLY : O_RDONLY, &stream);
    if (!status.ok()) {
        std::cerr << "Pool::open failed: " << status.error_str() << '\n';
        return 1;
    }
    std::unique_ptr<pain::FileStream> stream_guard(stream);
    std::cout << (create ? "created " : "opened ") << pool_name << ' ' << path << '\n';
    return 0;
}
