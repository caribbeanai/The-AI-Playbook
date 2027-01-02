# How to maintain a practical book on GitHub

By Adrian Dunkley

A reader who opens a single lesson from a search result should know what decision to make, what evidence to gather and how to check the result. Test the lesson from that starting point before reviewing the home page.

## Contents

[Design references](#design-references) · [Test a lesson](#test-a-lesson) · [Check a release](#check-a-release) · [Help readers find the book](#help-readers-find-the-book)

## Design references

These public projects informed the layout. The approximate star counts come from their GitHub pages, checked on 2 January 2027. Counts change. They explain how I chose examples to study and say little about what readers learn.

| Project | Design choice for this collection | Check it with a reader |
| --- | --- | --- |
| [Microsoft, Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) · 126k | Let readers choose a lesson by the task it covers. Place technical setup beside the activity that needs it. | Can a reader begin a paper exercise without installing anything? |
| [Microsoft, Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners) · 93k | Ask for an initial answer. Teach the method, then change one condition and ask again. | Does the second answer explain what changed? |
| [Donne Martin, System Design Primer](https://github.com/donnemartin/system-design-primer) · 383k | Pair a worked problem with a diagram and an explanation of the trade-off. | Can someone defend a different answer by naming the assumption it depends on? |
| [Andrej Karpathy, Neural Networks Zero to Hero](https://github.com/karpathy/nn-zero-to-hero) · 27k | Put the notebook link beside the problem it solves. Keep the sample small enough to trace by hand. | Can someone predict the next result before running a cell? |

## Test a lesson

Hand a colleague the exercise and hide the solution. Ask them to point to the source of the most consequential claim. If they quote the prompt, ask which document contains the evidence. If the example uses invented data, the case record itself should answer the question.

Read the first instruction aloud. Replace “improve accountability” with a request a reader can carry out, such as “write the name of the person who can stop this order”. Remove introductions that repeat the heading. Keep a warning where the reader faces the decision it concerns.

Ask a second reader to try the smallest change that would reverse the answer. Add the result to the answer key. A useful solution explains both the choice and the evidence that would change it.

## Check a release

- [ ] Compare the change with the previous version. Preserve earlier chapters, worked examples, links, licence terms and contributor credits. For a correction, record which source changed and why.
- [ ] Open the root README, one nested lesson and a return link on a phone. Test the same route in a downloaded copy. Follow [GitHub’s relative link guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes).
- [ ] Check every diagram at reading size. Include a short description and the full decision path in adjacent text. Keep the author and repository address legible on the graphic. See [W3C on complex images](https://www.w3.org/WAI/tutorials/images/complex/).
- [ ] Run scripts from a fresh copy using the documented command. Test one expected result, one boundary and one invalid input. Restart each notebook kernel, run all cells and compare outputs with the worked answer. Remove identifying data, credentials and local file paths.
- [ ] Check the byline, diagram credits, notebook metadata and the root [citation file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files). Preserve the authorship of quoted studies, borrowed assets and third-party code.
- [ ] Link the review to the changed files. Record what ran, what failed and what needs a human check. See [GitHub’s repository practices](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories).

## Help readers find the book

Give each chapter a descriptive heading and a stable path. Link it from the contents using the task name. A link labelled “Check the delivery dates on a Kingston route sheet” tells a dispatcher where it goes. Avoid a row of identical “Read more” links. See [Google’s guidance on links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).

For a country edition, check local names, language, currency, examples and source dates with a reader who works there. Swap out the country name as a test. If the page still works unchanged, look for a more specific problem and a source that addresses it. Keep each full translation at its own address and link the versions to one another. Distinguish a glossary from a translation. See [Google’s guidance on multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites).

A repository administrator can set a concise description and choose [GitHub topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) that describe the material. Check the public page signed out. On a separately hosted book site, inspect the published URLs and any indexing reports for that site. A functioning link shows that a reader can follow it. Only an observed search result confirms an appearance in that search, and [Google gives no indexing guarantee](https://developers.google.com/search/docs/fundamentals/seo-starter-guide).
