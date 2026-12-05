#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/vercel_api.hpp>. The authoritative flattened hurdcog API remains
// in ../vercel_api.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../vercel_api.hpp"
