'''
Stage 1 – Exercise 1: Understand return flow
Let's start with a very small problem. Don't underestimate it.

Problem: Write a recursive function that calculates the sum of numbers from 1 to n.

'''

# normal fn
def sum_of_numbers(n):
    total = 0
    for i in range(1, n+1):
        total+=i

    return total

def sum_of_numbers_recursive(n):
    # top down
    # base case
    if n == 0:
        return 0
    # eval
    # return
    return n + sum_of_numbers_recursive(n-1)

def sum_of_numbers_recursive(n):
    def find_sum(num):
        # bottom up
        # base case

        if num > n:
            return 0
        
        # eval
        # return
        return num + find_sum(num+1)
    
    return find_sum(1)

# print(sum_of_numbers_recursive(3))

"""
Stage 1 – Exercise 2: Recursive Array Traversal.
Problem: Find the sum of all elements in an array using recursion.

"""

nums = [2, 4, 6, 8]

# Expected output: 20

def find_array_sum(nums):
    def find_sum(n):
        if n >= len(nums):
            return 0
        return nums[n] + find_sum(n+1)
    
    return find_sum(0)

# print(find_array_sum(nums))

"""
Exercise 3 – Reverse a string using recursion
"""
s = "hello"

# Expected output: "olleh"

def reverse_string(s):
    def r_string(i):
        if i < 0:
            return ""
        
        return s[i] + r_string(i-1)
    
    return r_string(len(s)-1)

# print(reverse_string(s))

"""
Exercise 4 – Find an element
Current focus

Given an array, recursively check whether a target exists.
nums = [2, 5, 8, 10]
target = 8

# Expected: True
"""

def find_element(nums, target):
    def f_ele(i):
        # base case
        if i >= len(nums):
            return False
        
        if nums[i] == target:
            return True
            
        # eval
        # return
        return f_ele(i+1)
    
    return f_ele(0)

nums = [2, 5, 18, 10]
target = 8
# print(find_element(nums, target))

"""Find whether ANY element in the array is even."""
def check_even(nums):
    def helper(i):
        if i >= len(nums):
            return False
        
        elif nums[i]%2 == 0:
            return True
        
        return helper(i+1)
    
    return helper(0)


nums = [1, 3, 5, 8, 9]

# Expected: True
# print(check_even(nums))

"""
Exercise 6 – Generate all binary strings

Generate all strings of length 2 containing 0 and 1.
# Expected: ["00", "01", "10", "11"]

"""
def generate_binary_strings(l):
    binary_strings = {"0", "1"}

    def generate(res, cur_ind):
        if cur_ind == l:
            ans.append(''.join(res))
            return
        
        for char in binary_strings:
            res.append(char)
            generate(res, cur_ind+1)
            res.pop()

    ans = []
    generate([], 0)
    return ans

# print(generate_binary_strings(3))

"""Check whether an array is sorted"""
def is_sorted(nums):
    if len(nums) <=1:
        return True
    
    def helper(cur_ind):
        if cur_ind + 1 >= len(nums):
            return True
        
        # if nums[cur_ind] <= nums[cur_ind+1] and helper(cur_ind+1):
        #     return True
        
        # return False

        if nums[cur_ind] > nums[cur_ind+1]:
            return False
        
        return helper(cur_ind+1)
    
    return helper(0)

nums = [1, 5, 2, 4]  # True
# print(is_sorted(nums))

"""
Count occurrences recursively
Given an array and a target, return how many times the target appears.
"""
def count_occurence(nums, target):
    def helper(cur_ind, count):
        if cur_ind >= len(nums):
            return count
        
        if nums[cur_ind] == target:
            count +=1
        
        return helper(cur_ind+1, count)

    return helper(0, 0)

def count_occurence(nums, target):
    def helper(cur_ind):
        if cur_ind >= len(nums):
            return 0
        
        return helper(cur_ind+1) + (1 if nums[cur_ind] == target else 0)

    return helper(0)

nums = [2, 8, 2, 8, 2, 9]
target = 8

# Expected: 3
# print(count_occurence(nums, target))


"""
Word break
Input: s = "leetcode", wordDict = ["leet","code", "lee"]
Output: true
Explanation: Return true because "leetcode" can be segmented as "leet code".
"""

def wordBreak(s: str, wordDict: list[str]) -> bool:
    # intuition
    # iterate letter by letter, form word and check if it exists in wordDict
    # if not call the function recursively
    # if entire length exhausted then return false

    def form_word(cur_ind):
        if cur_ind == len(s):
            return True
        
        for j in range(cur_ind, len(s)):
            word = s[cur_ind:j+1]

            if word in wordDict and form_word(j+1):
                return True
            
        return False

    return form_word(0)

s = "applepenapples"
wordDict = ["apple","pen", "applepen"]
print(wordBreak(s, wordDict))