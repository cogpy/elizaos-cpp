#pragma once

// Compatibility forwarding wrapper for legacy include paths that use
// <elizaos/discord_summarizer.hpp>. The authoritative flattened hurdcog API remains
// in ../discord_summarizer.hpp; this shim prevents include-order/API drift without
// duplicating declarations.
#include "../discord_summarizer.hpp"
