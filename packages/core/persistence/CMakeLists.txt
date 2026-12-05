cmake_minimum_required(VERSION 3.16)
project(elizaos_persistence VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find SQLite3
find_package(SQLite3 REQUIRED)

# Create persistence library
add_library(elizaos_persistence STATIC
    src/persistence.cpp
)

target_include_directories(elizaos_persistence
    PUBLIC
        ${CMAKE_SOURCE_DIR}/include
    PRIVATE
        ${SQLite3_INCLUDE_DIRS}
)

target_link_libraries(elizaos_persistence
    PUBLIC
        SQLite::SQLite3
)

# Install targets
install(TARGETS elizaos_persistence
    ARCHIVE DESTINATION lib
    LIBRARY DESTINATION lib
)
