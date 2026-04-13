function factorial(n)
    if n < 0 then
        error("Input must be non-negative")
    end
    local result = 1
    for i = 2, n do
        result = result * i
    end
    return result
end

print(factorial(5))