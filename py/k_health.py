



# -----------------------------------------------------------------------------
# Follow-up: Debugging and Testing
#
# A teammate implemented the LRU cache from the previous question, but it
# doesn't work correctly.
#
# Your tasks:
#   1. Run the example and find what's wrong.
#   2. Fix the bugs. Note: the example does not cover every case.
#   3. Write tests that would have caught the problems.
#
# Please think out loud as you go. You can run the code at any time.
# -----------------------------------------------------------------------------


def create_lru_cache(capacity):
    return {"capacity": capacity, "values": {}, "order": []}


def get(cache, key):
    # The expected order should be different, any get val should be the first in the list
    # Bug: The return value for 3 should be Three and not None
    cache["order"].pop(key)
    cache["order"].append(key)
    #del cache["values"][oldest]
    value = cache["values"].get(key)
    if not value:
        return None
    return value


def put(cache, key, value):
    # Bug 1: The put key value should be added at the fist in the list and not as the lsat one
    if len(cache["values"]) == cache["capacity"]:
        # Cache is full: remove the least recently used key (the first one)
        oldest = cache["order"].pop(0)
        del cache["values"][oldest]

    cache["values"][key] = value
    cache["order"].append(key)


# -----------------------------------------------------------------------------
# Example from the previous question
# -----------------------------------------------------------------------------
def run_example():
    lru_cache = create_lru_cache(3)
    print ("lru_cache=%s" % (lru_cache))

    put(lru_cache, 1, "One")
    put(lru_cache, 2, "Two")
    put(lru_cache, 3, "Three")

    print(get(lru_cache, 1))  # Expected: "One"
    print(get(lru_cache, 2))  # Expected: "Two"
    print ("lru_cache=%s" % (lru_cache))

    put(lru_cache, 4, "Four")
    print ("lru_cache=%s" % (lru_cache))

    print(get(lru_cache, 3))  # Expected: None

    put(lru_cache, 1, "Uno")
    print ("lru_cache=%s" % (lru_cache))

    print(get(lru_cache, 1))  # Expected: "Uno"
    print(get(lru_cache, 2))  # Expected: "Two"
    print(get(lru_cache, 4))  # Expected: "Four"


# -----------------------------------------------------------------------------
# Your tests go here
# -----------------------------------------------------------------------------
def run_tests():
    pass


if __name__ == "__main__":
    run_example()
    run_tests()



#############################

"REST APIs allow us to integrate different DevOps tools and automate workflows. 
For example, I can use Python to trigger a Jenkins build, retrieve its status, query JFrog for security scan results, and send notifications to Slack without manual intervention."

Jenkins / GitHub Actions: Trigger builds and retrieve pipeline status.
JFrog Artifactory: Upload/download artifacts and retrieve metadata.
JFrog Xray: Trigger security scans and retrieve vulnerability reports.
GitHub: Create PRs, retrieve commits, and manage repositories.
Slack: Send automated build failure notifications.
Monitoring tools: Retrieve metrics and report system health.

Using the requests library to retrieve a Jenkins job status:
	import requests

	url = "https://jenkins.example.com/job/my-job/api/json"

	response = requests.get(url, auth=("user", "token"))
	response.raise_for_status()

	data = response.json()
	print(data["lastBuild"]["result"])


###########################

4. Python automation
High priority

- Python subprocess and multiprocessing.
- REST API integrations.
- JSON/YAML processing.
- Logging and exception handling.
- Writing automation scripts for CI/CD.
- Managing retries and timeouts.
Typical question: Write a Python script that checks multiple build jobs, identifies failures, and generates a report.



. Python fundamentals
1. What are the main differences between a list and a tuple?
2. What is a dictionary in Python?
3. What is the difference between == and is?
4. What is the difference between mutable and immutable objects?
5. What is the purpose of indentation in Python?
6. What is the difference between break, continue, and pass?
7. What is the difference between None, False, and 0?
2. Functions and error handling
8. How do you define a function in Python?
9. What is the difference between a function argument and a parameter?
10. What is the purpose of return?
11. What is exception handling? Explain try, except, and finally.
12. What is the difference between raise and return?
3. Python modules and files
13. What is a Python module?
14. What is the purpose of import?
15. How do you read and write a file in Python?
16. What is the purpose of with open()?
17. How do you read environment variables in Python?
4. Practical DevOps Python
18. What is the purpose of the subprocess module?
19. How can Python make REST API calls?
20. What is the difference between multithreading and multiprocessing?


Small coding exercises
I would also practice these five very basic exercises:
- Write a script that prints numbers from 1 to 10.
- Write a function that checks whether a number is even or odd.
- Find the largest number in a list.
- Count how many times each word appears in a sentence.
- Read a text file and count the number of lines.
