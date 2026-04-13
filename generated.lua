function fibonacci(n)
    if n <= 0 then return 0 end
    local a, b = 0, 1
    for i = 2, n do
        a, b = b, a + b
    end
    return b
end