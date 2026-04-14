function bubbleSort(arr)
    local n = #arr
    repeat
        local newn = 0
        for i = 1, n - 1 do
            if arr[i] > arr[i + 1] then
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                newn = i
            end
        end
        n = newn
    until n <= 1
end