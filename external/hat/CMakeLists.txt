# Human-Agent Teaming coordination and local protocol implementation.
add_library(elizaos-hat STATIC
    src/hat.cpp
)

target_include_directories(elizaos-hat PUBLIC
    ${CMAKE_SOURCE_DIR}/include
)

target_compile_features(elizaos-hat PUBLIC cxx_std_17)

target_link_libraries(elizaos-hat
    elizaos-core
)
