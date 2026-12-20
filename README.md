# What makes developers like AI tools at work?

An analysis of the 2026 Stack Overflow Developer Survey (30,903 responses), written for a company that sells AI coding tools.

**Main finding:** developers whose employers measure or evaluate AI use are the most likely to use a coding assistant daily, but they like AI tools less than developers given approved tools and guidance.

![Findings slide](output/findings_slide.png)

## Findings

| Employer's approach | Favorable to AI tools | Use a coding assistant daily | Favorable, daily users only |
|---|---|---|---|
| Approved tools + guidance | 69.1% (n=2,897) | 60.9% (n=3,144) | 79.6% (n=1,913) |
| Varies by team | 63.7% (n=1,853) | 55.5% (n=2,088) | 76.1% (n=1,158) |
| Expected for some work | 61.5% (n=1,416) | 67.1% (n=1,495) | 70.5% (n=1,002) |
| Optional | 60.4% (n=3,284) | 40.9% (n=3,887) | 76.1% (n=1,587) |
| Measured or evaluated | 59.9% (n=1,264) | 74.7% (n=1,335) | 66.8% (n=996) |

Each percentage is a share of people who answered the questions involved, not of everyone surveyed.

### Does it hold up?

- **Experience and company size:** guided developers are more favorable than measured ones in every band, by 5 to 12 points.
- **Country:** the gap is 11 points in the US. It also appears in Germany, the UK and Canada, but is only 2 points in India. Outside the US, at least one group in each country has fewer than 300 people, so treat those as hints.
- **Amount of use:** the gap remains when comparing only daily users (79.6% vs 66.8%).

### The finding that didn't fit

Liking and trust don't move together. Developers in measured workplaces are the *most* likely to trust AI for many tasks (31.9%, against 24.6% with guidance). So the claim here is about liking AI tools, not trusting them.

## Limits

- The survey is self-selected, so it isn't a random sample of developers.
- It shows that policy and attitude go together, not that one causes the other.
- Figures are unweighted because the public file has no weight column. Response counts match the published tables exactly; some published percentages differ by 0.1 point.

## Run it

Needs Python 3.11 or later.

```
pip install -r requirements.txt
python download_data.py
python analysis.py
python make_slide.py
pytest
```

The download is about 122 MB and is checked against a known checksum. The tests compare the analysis with Stack Overflow's published counts.

## Credits

Data: *Stack Overflow Developer Survey 2026*, Stack Exchange Inc., under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/). Built with help from Claude Code.
