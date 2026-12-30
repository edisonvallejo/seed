#pragma once

#include <array>
#include <cstddef>
#include <optional>
#include <utility>

namespace seed {

// Fixed-capacity FIFO circular buffer (zero heap allocation).
// @req REQ-001
template <typename T, std::size_t Capacity>
class RingBuffer {
 public:
  // @req REQ-001, REQ-002
  [[nodiscard]] bool push(T value) {
    if constexpr (Capacity == 0) {
      (void)value;
      return false;
    } else {
      if (full()) {
        return false;
      }
      storage_[tail_].emplace(std::move(value));
      tail_ = (tail_ + 1) % Capacity;
      ++size_;
      return true;
    }
  }

  // @req REQ-001, REQ-003
  std::optional<T> pop() {
    if constexpr (Capacity == 0) {
      return std::nullopt;
    } else {
      if (empty()) {
        return std::nullopt;
      }
      std::optional<T> item = std::move(storage_[head_]);
      storage_[head_].reset();
      head_ = (head_ + 1) % Capacity;
      --size_;
      return item;
    }
  }

  [[nodiscard]] std::size_t size() const noexcept { return size_; }
  [[nodiscard]] constexpr std::size_t capacity() const noexcept { return Capacity; }
  [[nodiscard]] bool empty() const noexcept { return size_ == 0; }
  [[nodiscard]] bool full() const noexcept { return size_ == Capacity; }

 private:
  std::array<std::optional<T>, Capacity> storage_{};
  std::size_t head_{0};
  std::size_t tail_{0};
  std::size_t size_{0};
};

}  // namespace seed
