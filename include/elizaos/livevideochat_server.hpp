#pragma once
// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/livevideochat_server.hpp>. The authoritative flattened hurdcog API remains
// in ../livevideochat_server.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../livevideochat_server.hpp"
