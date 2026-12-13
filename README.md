# Hi, I'm Drew Newman 👋

I'm a Computer Science student at Blue Mountain Christian University, graduating in Spring 2028. I'm an aspiring software engineer interested in full-stack development, backend systems, DevOps, and cybersecurity.

I enjoy turning ideas into practical, reliable programs and improving them through testing, feedback, and iteration.

## Technical Stack

- **Languages:** Python, C, JavaScript, HTML, CSS
- **Backend and data:** Node.js, Express, PostgreSQL
- **Tooling and deployment:** Git, GitHub Actions, Docker, Google Cloud Run, GCC
- **Currently learning:** APIs, web frameworks, databases, data analysis, DevOps, and cloud infrastructure

## Featured Project · Rotate Array Technical Interview

For my Python technical interview project, I implemented an in-place right rotation of an integer array. I compared copying into a second array with converting the input into a linked list, then chose three manual reversals to keep the original array and use constant extra space. Two custom nodes hold the left and right indices during each reversal. Reducing the rotation count modulo the array length handles counts larger than the input, while early returns handle empty arrays, single elements, and zero effective rotations. The final solution runs in O(n) time and O(1) extra space. I explained the approach in a five-step analysis and verified the expected outputs with six assertion cases.

The interview brought together my software development, data science, and entrepreneurship interests. Software development was the core of the work: choosing a data structure, reasoning about complexity, and testing edge cases. My interest in data science shaped how I used concrete test inputs and expected outputs to check the result. The entrepreneurship connection was communicating a trade-off clearly. I had to explain what the solution accomplished, why I chose it, and when simpler integer pointers would make sense for someone maintaining the code.

![Six passing Python test cases from the Rotate Array demonstration.](assets/rotate-array-demo.png)

[Project README and Python source](projects/rotate-array)

## Golfer Search Optimization

I built a C search tool that counts golfers who are available, within a requested skill range, and close enough to play. The original version walked a linked list and inspected every profile on every query. I moved available profiles into a contiguous array, sorted them by skill, and used binary searches to narrow the range before running the distance check. The final implementation preserved the original results and ran 14.99× faster for search at one million profiles, reducing median latency from 5.967 ms to 0.398 ms per query with both builds compiled at GCC -O2. I measured setup separately because building the index takes extra time. On the test workload, that cost paid off after about seven queries.

This project connects my software development, data science, and entrepreneurship interests. Software development drove the C implementation, correctness checks, and compiler analysis. I applied my interest in data science by using fixed inputs, repeated benchmark trials, and medians to compare the designs. Entrepreneurship shaped the problem I chose: fast local discovery is something a golf matchmaking product could use, and the benchmark helped me decide when an index would be worth maintaining. I built Fairway Match separately as a live web app that explores the same golfer-discovery problem from the product side.

![Benchmark table comparing the linked-list baseline, full-array scan, and final skill index across four dataset sizes.](assets/golfer-search-benchmark.png)

[Source code and benchmark results](https://github.com/Bigdbetd/golfer-search-optimization)

### Fairway Match

A golf matchmaking app where players can opt into discovery, filter profiles by city and skill, and create or join rounds. Built with Node.js, Express, and PostgreSQL, packaged with Docker, and deployed to Google Cloud Run through GitHub Actions.

[Live app](https://fairway-match-1053892050255.us-central1.run.app/) · [Source code](https://github.com/Bigdbetd/fairway-match)

## Beyond Code

As a college student and competitive athlete, I bring discipline, teamwork, curiosity, and a continuous-improvement mindset to every project. I'm especially interested in sports technology, cybersecurity, and understanding how complex systems work.

## Connect

- [LinkedIn](https://www.linkedin.com/in/drew-newman-88623b358/)
- [Download my résumé (PDF)](assets/drew-newman-resume.pdf)
- [Explore my other repositories](https://github.com/Bigdbetd?tab=repositories)

---

Thanks for visiting my profile. I'm always learning, building, and looking for opportunities to collaborate.
