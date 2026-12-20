cmake_minimum_required(VERSION 3.25)
project(pain_examples LANGUAGES CXX)

find_package(pain CONFIG REQUIRED)

add_executable(open_stream cpp/open_stream.cc)
target_link_libraries(open_stream PRIVATE pain::pain)
