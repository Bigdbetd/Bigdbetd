# Hi, I'm Drew Newman 👋

I'm a Computer Science student at Blue Mountain Christian University, graduating in Spring 2028. I'm an aspiring software engineer interested in full-stack development, backend systems, DevOps, and cybersecurity.

I enjoy turning ideas into practical, reliable programs and improving them through testing, feedback, and iteration.

## Technical Skills

- **Languages:** C, Python, JavaScript, HTML, CSS
- **Tools:** Git, GitHub Actions, Docker, Google Cloud Run, PostgreSQL, GCC
- **Currently learning:** APIs, web frameworks, databases, data analysis, DevOps, and cloud infrastructure

## Featured project · Golfer Search Optimization

I built a C search tool that counts golfers who are available, within a requested skill range, and close enough to play. The original version walked a linked list and inspected every profile on every query. I moved available profiles into a contiguous array, sorted them by skill, and used binary searches to narrow the range before running the distance check. The final implementation preserved the original results and ran 14.99× faster for search at one million profiles, reducing median latency from 5.967 ms to 0.398 ms per query with both builds compiled at GCC -O2. I measured setup separately because building the index takes extra time. On the test workload, that cost paid off after about seven queries.

This project connects my software development, data science, and entrepreneurship interests. Software development drove the C implementation, correctness checks, and compiler analysis. I applied my interest in data science by using fixed inputs, repeated benchmark trials, and medians to compare the designs. Entrepreneurship shaped the problem I chose: fast local discovery is something a golf matchmaking product could use, and the benchmark helped me decide when an index would be worth maintaining. I built Fairway Match separately as a live web app that explores the same golfer-discovery problem from the product side.

![Benchmark table comparing the linked-list baseline, full-array scan, and final skill index across four dataset sizes.](assets/golfer-search-benchmark.png)

[Source code and benchmark results](https://github.com/Bigdbetd/golfer-search-optimization)

### Fairway Match

A golf matchmaking app where players can opt into discovery, filter profiles by city and skill, and create or join rounds. Built with Node.js, Express, and PostgreSQL, packaged with Docker, and deployed to Google Cloud Run through GitHub Actions.

[Live app](https://fairway-match-1053892050255.us-central1.run.app/) · [Source code](https://github.com/Bigdbetd/fairway-match)

## Current Projects

- **Product Recommendation Engine:** A Python tool that uses lists, sets, intersections, and match-based ranking.
- **CampusConnect:** A campus events application featuring event data collection, APIs, SQLite, routes, templates, and testing.
- **MotivateMe:** A Python MVP focused on motivation and goal tracking.

## Learning Goals

- Grow as a full-stack and backend engineer.
- Build stronger skills in APIs, databases, cloud infrastructure, and deployment.
- Practice testing and collaborative software development workflows.

## Beyond Code

As a college student and competitive athlete, I bring discipline, teamwork, curiosity, and a continuous-improvement mindset to every project. I'm especially interested in sports technology, cybersecurity, and understanding how complex systems work.

## Connect

- [LinkedIn](https://www.linkedin.com/in/drew-newman-88623b358/)
- Explore my repositories here on GitHub.

---

Thanks for visiting my profile. I'm always learning, building, and looking for opportunities to collaborate.
