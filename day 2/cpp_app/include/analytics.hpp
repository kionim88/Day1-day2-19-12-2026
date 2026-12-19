// include/analytics.hpp — расширение системы по 
принципу OCP
#pragma once
#include 
#include 
#include "models.hpp"
namespace taskflow {
struct SummaryReport {
size_t total = 0;
size_t done = 0;
double completion_rate = 0.0;
std::map by_priority;
};
SummaryReport build_summary(const 
std::vector& tasks);
}