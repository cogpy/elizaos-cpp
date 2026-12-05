#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/ljspeechtools.hpp>. The authoritative flattened hurdcog API remains
// in ../ljspeechtools.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../ljspeechtools.hpp"
