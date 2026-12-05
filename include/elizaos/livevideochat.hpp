#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/livevideochat.hpp>. The authoritative flattened hurdcog API remains
// in ../livevideochat.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../livevideochat.hpp"
