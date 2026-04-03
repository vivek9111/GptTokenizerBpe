class MergesLoader:

    @staticmethod
    def serialize(merges):
        """
        Convert merges list → human-readable JSON list.
        Each entry shows the merge rank, left/right byte lists, merged bytes, and decoded text.
        """
        serialized = []

        for rank, (pair, _) in enumerate(merges, 1):
            left  = [pair[0]] if isinstance(pair[0], int) else list(pair[0])
            right = [pair[1]] if isinstance(pair[1], int) else list(pair[1])
            merged = left + right

            try:
                text = bytes(merged).decode("utf-8")
            except UnicodeDecodeError:
                text = "<bytes: " + ",".join(hex(b) for b in merged) + ">"

            serialized.append({
                "rank": rank,
                "left": left,
                "right": right,
                "merged": merged,
                "text": text
            })

        return serialized

    @staticmethod
    def deserialize(data):
        """
        Supports both the new {rank, left, right, merged, text} format and
        the legacy [[pair_left, pair_right], new_token] format.
        """
        merges = []

        for item in data:
            # New format: dict with left/right/merged keys
            if isinstance(item, dict):
                left   = item["left"]
                right  = item["right"]
                merged = item["merged"]
            # Legacy format: [[left_bytes, right_bytes], merged_bytes]
            else:
                pair_list, merged_list = item
                left   = pair_list[0]
                right  = pair_list[1]
                merged = merged_list

            pair = (
                left[0]  if len(left)   == 1 else tuple(left),
                right[0] if len(right)  == 1 else tuple(right),
            )
            new_token = merged[0] if len(merged) == 1 else tuple(merged)

            merges.append((pair, new_token))

        return merges