# 175 - Combine Two Tables

**Platform:** LeetCode | **Difficulty:** Easy | **Topics:** Database
**Problem Link:** https://leetcode.com/problems/combine-two-tables/

> Notes written by AI from your accepted solution.

---

## 1. Your Solution (Optimal)

- **Approach:** LEFT JOIN
- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(n)`
- **Summary:** The user performs a LEFT JOIN between Person and Address on personId, selecting all persons and their address details if available.

```sql
# Write your MySQL query statement below
select a.firstName,a.lastName,b.city,b.state from Person a left join Address b on a.personId=b.personId;
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. Identify that every person must appear in the result, even if they have no address.
2. Choose LEFT JOIN to keep all rows from Person and match Address rows where possible.
3. Join on the common key personId between the two tables.
4. Select firstName and lastName from Person, and city and state from Address.
5. The query returns NULL for city and state when no matching address exists.

---

## 3. Another Way (slower, still accepted)

- **Approach:** Subquery with correlated SELECT
- **Time Complexity:** `O(n^2)`
- **Space Complexity:** `O(n)`
- **How it works:** Uses correlated subqueries to fetch city and state for each person, which is less efficient than a join but still correct.

> ⚠️ Written by AI and **not tested** by a judge. Check it before relying on it.

```sql
SELECT firstName, lastName, (SELECT city FROM Address WHERE Address.personId = Person.personId) AS city, (SELECT state FROM Address WHERE Address.personId = Person.personId) AS state FROM Person;
```

---

## 4. Other Approaches

| Approach | Time | Space | Idea / Trade-off |
|---|---|---|---|
| **RIGHT JOIN with swapped tables** | `O(n)` | `O(n)` | Performs a RIGHT JOIN from Address to Person, preserving all Person rows while matching addresses. |
| **UNION of inner join and persons without address** | `O(n)` | `O(n)` | Combines matched pairs with unmatched persons using UNION, explicitly handling missing addresses. |

---

## 5. Key Revision Takeaways

- Use LEFT JOIN when you need all rows from the left table regardless of matches in the right table.
- Non-matching columns from the right table will appear as NULL.
