<div align="center">

<h3><code>sarath@github ~ $ whoami</code></h3>

<table>
  <tr>
    <td valign="top"><img src="./ascii-portrait.svg" width="370" /></td>
    <td valign="top"><img src="./info-card.svg" width="490" /></td>
  </tr>
</table>

<h3><code>sarath@github ~ $ gh contributions --last-year</code></h3>

<img src="./contrib-heatmap.svg" width="860" />

<br />
<br />

<sub>
<a href="https://sarathsasi.ardiva.net/">Website</a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/sarath-sasi-ios/">LinkedIn</a> &nbsp;·&nbsp;
<a href="https://stackoverflow.com/users/4264233/sarath-sasi">Stack Overflow</a> &nbsp;·&nbsp;
<a href="https://github.com/sarathdev?tab=repositories">Repositories</a>
</sub>

</div>

<!--
  The three SVGs are generated, not hand-drawn:

    python scripts/prep_photo.py avatar-photo.webp  # knocks out backdrop -> portrait.png
    python scripts/ascii_to_svg.py             # portrait.png -> ascii-portrait.svg
    python scripts/make_info_card.py           # -> info-card.svg
    python scripts/fetch_contributions.py      # public calendar -> data/contributions.json
    python scripts/render_heatmap_svg.py       # -> contrib-heatmap.svg

  The portrait and info card only change when the avatar or the details change.
  .github/workflows/update-profile-art.yml refreshes the heatmap daily.
-->
