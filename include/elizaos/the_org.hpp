#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/the_org.hpp>. The authoritative flattened hurdcog API remains
// in ../the_org.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../the_org.hpp"
