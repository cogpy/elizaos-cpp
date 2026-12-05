#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/llama_cpp.hpp>. The authoritative flattened hurdcog API remains
// in ../llama_cpp.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../llama_cpp.hpp"
