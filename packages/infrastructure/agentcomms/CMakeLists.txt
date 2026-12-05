# Stage 2 implementation - agentcomms with basic networking infrastructure
add_library(elizaos-agentcomms STATIC
    src/agentcomms.cpp
    src/agentcomms_enhanced.cpp
)

target_include_directories(elizaos-agentcomms PUBLIC
    ${CMAKE_SOURCE_DIR}/include
    ${CMAKE_SOURCE_DIR}/include
)

target_link_libraries(elizaos-agentcomms 
    elizaos-core
)

# On Windows, link Winsock2 for socket operations.
if(WIN32)
    target_link_libraries(elizaos-agentcomms ws2_32)
endif()
