#pragma once
#include <algorithm>
#include <cstdint>
#include <functional>
#include <future>
#include <memory>
#include <optional>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include "client-auto.hpp"
#include "client-discord.hpp"
#include "client-telegram.hpp"
#include "client-twitter.hpp"
#include "core.hpp"

namespace elizaos {

// NOTE: This is auto-generated approximate C++ code
// Manual refinement required for production use



std::future<void> initializeClients(Character character, IAgentRuntime runtime);

} // namespace elizaos
