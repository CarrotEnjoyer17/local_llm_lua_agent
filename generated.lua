function fibonacci(n)
    if n == nil or n <= 0 then return nil end
    local a, b = 0, 1
    for i = 3, n do
        a, b = b, a + b
    end
    return b
end