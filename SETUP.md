# Hithesh Gopal Rengan — portfolio

Open index.html directly to preview the prebuilt site. No dependencies in the browser.
To update, use Python 3.9+ (standard library), Git and your existing GitHub Pages site.

Run `python3 build.py` manually after each change to assignments, courses or badges. All three included logos link to https://www.credly.com/users/hithesh-gr.

## Install on macOS

Run in a fresh working directory, with the ZIP in Downloads.

    unzip ~/Downloads/HGR-Portfolio.zip -d HGR-update
    git clone https://github.com/Hithesh54/hithesh54.github.io.git
    cd hithesh54.github.io
    git switch -c portfolio-archive
    cp -R ../HGR-update/kit/. .
    python3 build.py
    python3 -m http.server 8000 --bind 127.0.0.1

Visit http://127.0.0.1:8000/ and stop the server with Control-C.
Copying replaces the four HTML pages on the new branch. It preserves unrelated files.
The Documents page uses assets/documents/resume.pdf if present, then the older résumé
already in the repo, then an email link. Review the résumé before publishing.
The existing transcript PDF is still public even without a link. Remove it separately
if undesired. A deletion does not remove older commits.

## Add work

1. Edit courses.csv in a text editor. Use Graduate or Undergraduate, a unique code,
   and a short display title. Quote fields containing commas. Rebuild with python3 build.py.
   A code such as POL S 368 becomes pol-s-368. Existing course titles are short labels,
   not official catalog titles. Review recent classes against your current record.
2. Copy only public, reviewed work directly into assets/documents/<course-slug>/.
   Example using a PDF you have saved under this name:

       cp ~/Downloads/09-HusKey-Testing.pdf assets/documents/imt-555/
       python3 build.py

   Use 01-, 02-, ... for ordering. Filenames become titles. Supported file types are
   PDF, PPTX, DOCX, IPYNB, ZIP, CSV, TXT, XLSX, PNG and JPG. Prefer PDF for reading.
   Never commit private material, even if it is hidden or unsupported. Exclude student
   IDs, grades, secrets, instructor material and work you cannot share.
3. For credentials, add the issuer image to assets/badges and a row to credentials.csv.
   Optional third column is a public HTTPS verification URL for your own credential.
   Check award and badge usage terms. The Python Institute logo avoids assuming an exam level.
4. Edit page content and templates in build.py, styles in portfolio.css and filtering
   in filter.js. Generated HTML is replaced on every build. If deleting a course,
   remove its old generated page and any public files separately. Update any project links.
5. Rebuild, preview, check the course and open the document. Stage reviewed files only.

       git add build.py courses.csv credentials.csv portfolio.css filter.js assets/badges courses index.html classes.html projects.html docs.html
       git add assets/documents/imt-555/09-HusKey-Testing.pdf
       git diff --cached --stat
       git commit -m "Add coursework archive and certification header"
       git push -u origin portfolio-archive

   Skip the example PDF command if you did not add that PDF. Merge the branch via a
   GitHub pull request into the Pages publishing branch after reviewing the diff.
   Empty folders are not tracked by Git. Run python3 build.py after each fresh clone.
   To undo a deployed change, revert the merged pull request.

## Artwork sources

- Existing portfolio portrait at https://hithesh54.github.io/assets/images/WebsitePP.jpg
- https://www.credly.com/org/comptia/badge/comptia-security-ce-certification
- https://www.credly.com/org/googlecareercertificates/badge/google-cybersecurity-certificate
- https://pythoninstitute.org/pcpp1 (issuer logo)

These are public program graphics, not proof of individual credential ownership.
