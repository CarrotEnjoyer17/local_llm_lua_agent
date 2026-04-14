function quicksort(arr)
    local function partition(left, right)
        local pivot = arr[right]
        local i = left - 1
        for j = left, right - 1 do
            if arr[j] <= pivot then
                i = i + 1
                arr[i], arr[j] = arr[j], arr[i]
            end
        end
        arr[i + 1], arr[right] = arr[right], arr[i + 1]
        return i + 1
    end

    local stack = {}
    table.insert(stack, {left = 1, right = #arr})

    while #stack > 0 do
        local current = table.remove(stack)
        if current.right > current.left then
            local pivotIndex = partition(current.left, current.right)
            table.insert(stack, {left = current.left, right = pivotIndex - 1})
            table.insert(stack, {left = pivotIndex + 1, right = current.right})
        end
    end

    return arr
end