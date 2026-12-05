#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/plugins_automation.hpp>. The authoritative flattened hurdcog API remains
// in ../plugins_automation.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../plugins_automation.hpp"
