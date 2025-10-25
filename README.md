# 📖 Online Book Companion

**Can we make food computable?** Food and cooking are multifaceted endeavors involving a host of factors-geo-cultural attributes, flavor profiles, cooking methods, nutritional profiles, and health associations, among others. Meticulous compilation of structured data on all of these facets is critical for making food computable.

**What decides the uniqueness of a cuisine?** French cuisine is different from Indian cuisine. And so is Mexican cuisine distinct from Thai cuisine. What determines the identity of a cuisine? While expert chefs will have qualitative answers to this question, looking through the lens of data, quantitative analysis points to 'culinary fingerprints' that highlight the essence of regional cuisines.

# Description

This is an Online book with details related to some work done by the teams on various datasets, contains visualisations for understanding the data in an intutive and a simpler way.

## 📂 Project Structure

```plaintext
📁 Winter24_webdev_book
│
├── 📄 index.html    # Main entry point of the book
├── 📁 pages
│   ├── 📁 OFF
│   ├── 📁 FDB
│   ├── 📁 FNDDS
│   ├── 📁 RDB
│   └── 📁 CFDB
│   # Other pages in png formats
├── 📁 css
│   ├── basic.css   # Styling for the pages
│   ├── cfdb.css   
│   ├── docs.css   
│   ├── fndds.css   #One custom style added
│   ├── jquery.ui.css   
│   └── jquery.ui.html4.css  
├── 📁 assets
├── 📁 infographics
│    ├── 📁 CFDB
│    ├── 📁 FDB_graphs
│    ├── 📁 FNDDS
│    ├── 📁 FNDDS_Ratios
│    ├── 📁 RDB_Graphs
│    └── 📁 OFF
├── 📁 graphs
├── 📁 extras
├── 📁 js
├── 📁 lib
│   ├── compress.sh
│   ├── hash.js
│   ├── scissor.js
│   ├── scissor.min.js
│   ├── turn.html4.js
│   ├── turn.html4.min.js  
│   ├── turn.js  
│   ├── turn.min.js 
│   ├── zoom.js  
│   └── zoom.min.js    
└── 📄 README.md    
```

## PAGE CREATION

1. **ADDING A PAGE TO THE SITE**

   - To add a page in the book you have to simply add a div block inside this parent div:  
     Example:

   ```html
   <div id="flipbook" class="flipbook"></div>
   ```

   - If the page is supposed to be blank, just leave the div empty:

   ```html
   <div></div>
   ```

   - The page numbers have been automated with a CSS class about. So whenever a new page will be added, also add an 'about' class to the div the page numbers will automatically be added to the page with an exception of a blank page in which no page number will be displayed.

2. **ADDING A CHAPTER TO THE CONTENTS PAGE**  
   Add your desired content (e.g., text, images, or other media) inside the `div`.
   Custom styles can be added using CSS rule in directory mentioned above.

   - **Chapter:** Add an anchor tag (`<a></a>`) inside `<li></li>` tag and then add the chapter number,name and page number inside the `<a></a>` tag.Particularly, bold tag (`<b></b>`) will hold thechapter number & name and the `<span></span>` tag will hold the page number.

   - **Sub Topic:** Add an `<a2></a2>` tag inside `<li></li>` tag and then add the sub topics and theirpage numbers to the `<a2></a2>` tag. Particularly,the `<span></span>` tag will hold the pagenumber.

   - **Note:** The chapters and sub chapters on thecontents page are automatically linked to thepage whose page number is entered in the span tag.

3. **INTRODUCTORY PAGE OF A CHAPTER**

   - Div: The page’s div has to have the ‘about’
     class for basic format of a chapter’s page to be applied like this: `<div class=”about”></div>`.
   - Heading: Has to be contained in `<h1></h1>` tag.
   - First Paragraph: Has to be contained in a `<p></p>` tag with class ‘capital’ (to capitalise the first letter of that para) like this: `<p class=”capital”></p>`.
   - All other paragraphs: Have to be contained in a normal `<p></p>` tag.
   - Note: For the last paragraph you will have to check through trial and error that howmuch text can fit into the page.

4. **ADD YOUR OWN CSS RULE**  
   Add your own css rule in the CSS directory to use your own classes in the divs for more curtomizablity.

   - Add your own css file in the below mentioned directory.

   ```
   📁 Winter24_webdev_book
   ├── 📁 css
        ├── <filename>.css
   ```

   - In the index.html in the root folder, locate script tag with a wrapper like below located above the footer.

   ```html
   <script>
     // Load the HTML4 version if there's not CSS transform
     yepnope({
       test: Modernizr.csstransforms,
       yep: ["lib/turn.js", "css/jquery.ui.css"],
       nope: ["lib/turn.html4.min.js", "css/jquery.ui.html4.css"],
       both: ["css/basic.css", "css/fndds.css", "css/cfdb.css"],
       complete: loadApp,
     });
   </script>
   ```

   - Add your CSS rule here like in the 'both' attribute. `"css/<filename>.css"`

## 🗑️ PAGE DELETION

**Edit the HTML FILE**  
 Open the `index.html` file and locate the `div` element that contains the content you want to remove. Carefully identify the `div` block by its `id` or class name to ensure you are deleting the correct section. Once located, remove the entire `div` block from the HTML file. This action will delete the page content from the book.

## ADDING/REMOVING GRAPHS AND MEDIA

**1. ADDING GRAPHS AS MEDIA FILES**
- Locate the pages directory in the above structure.
- create a folder

    ```plaintext
        📁 Winter24_webdev_book
            ├── 📁 pages
                ├── 📁 <Folder Name>
    ```
- Keep adding your media there.

**2. ADDING GRAPHS AS HTML FILES**
- Locate the infographics directory in the above structure.
- create a folder

    ```plaintext
    📁 Winter24_webdev_book
        ├── 📁 infographics
            ├── 📁 ```<Folder Name>```
    ```
- Keep adding your html files there.

**3. REMOVAL OF GRAPHS AND MEDIA**
- Locate the infographics directory in the above structure.

    ```plaintext
    📁 Winter24_webdev_book
        ├── 📁 infographics
        ├── 📁 pages
    ```
- Delete the files added before from their repective sub-directory,
- For identification go through all diretories and remove the one to be discarded.


## 📜 Sample Code

### `index.html` An Intro Page

```html
<div id="HeadingPage">
  <h2>FNDDS Statistics</h2>
</div>
```

### `index.html` A Page with content

```html
<div class="about">
  <p style="margin-top: 30px">
    data on the health impacts of ingredients, one can attempt to create tasty
    and healthy recipes.
  </p>
  <p>
    <b>How can we mine alternative sweeteners with the help of a computer?</b>
    Increasingly, the food and beverages industry is under pressure to cut down
    on sugar and salt linked with lifestyle disorders. One possible way to
    achieve this goal is to find natural or nature-like alternatives. The
    chemical structure of a flavor molecule specifies the taste. However,
    finding simple rules for predicting taste based on structural features has
    been an unsolved problem. A data-driven approach to this problem leads to
    computational models that run through a battery of chemical features
    relating to taste. Mining alternative compounds with a desirable taste
    profile is bound to revolutionize the food and beverages industry.
  </p>
  <p>
    <b>Can data help make food sustainable?</b> As we stare at the prospect of
    feeding 10 billion people in the not-so-distant future, the need to make
    food sustainable becomes highly relevant. Data-driven approaches can help us
    arrive at guilt-free and environmentally sustainable food.
  </p>
</div>
```

### `index.html` A Page with a Graph

```html
<div class="radar about">
  <h1>Functional Groups Statistics</h1>
  <a href="infographics/radar.html" target="_blank" rel="noopener noreferrer"
    ><img
      src="pages/radar.gif"
      style="margin-top: 8%; margin-left: 15%; width: fit-content; height: 200px;"
  /></a>
  <hr />
  <p>
    The radar chart showing the statistics of top 10 functional groups in
    FlavorDB.
  </p>
</div>
```

### `index.html` A Page with several Graphs

```html
<div>
  <div class="layout about">
    <h1>Data Analytics of 22:6 n-3</h1>
    <div>
      <div>
        <select id="f22-6-n-3">
          <option value="histogram">Histogram</option>
          <option value="violin_plot">Violin Plot</option>
          <option value="box_plot">Box Plot</option>
        </select>
        <script>
          document
            .querySelector("#f22-6-n-3")
            .addEventListener("change", function () {
              var value = this.value;
              var imgSrc = "pages/FNDDS/" + value + "_22_6_n_3.gif";
              document.querySelector("#f22_6_n_3 img").src = imgSrc;
              var link =
                "infographics/FNDDS_Ratios/22_6_n_3/" + value + ".html";
              document.querySelector("#f22_6_n_3 a").href = link;
            });
        </script>
      </div>
      <div id="f22_6_n_3">
        <a
          href="infographics/FNDDS_Ratios/22_6_n_3/histogram.html"
          target="_blank"
          rel="noopener noreferrer"
        >
          <img
            src="pages/FNDDS/histogram_22_6_n_3.gif"
            style="margin-top: 7%; margin-left: 9%; width: 380px; height: 200px; object-fit: cover;"
          />
        </a>
      </div>
    </div>
    <hr />
    <p>
      The visualizations include a histogram, box plot, and violin plot, showing
      the concentration of 22:6 n-3.
    </p>
  </div>
  <div></div>
</div>
```

### This is the drop down functionality for the above page with several Graphs.

```html
<script>
  document.querySelector("#f22-6-n-3").addEventListener("change", function () {
    var value = this.value;
    var imgSrc = "pages/FNDDS/" + value + "_22_6_n_3.gif";
    document.querySelector("#f22_6_n_3 img").src = imgSrc;
    var link = "infographics/FNDDS_Ratios/22_6_n_3/" + value + ".html";
    document.querySelector("#f22_6_n_3 a").href = link;
  });
</script>
```

### A sample of CSS rule you can add for your own convienence and customisation.

```css
.flipbook .layout {
  font-family: "Stempel-Garamond-W01-Roman";
}

.flipbook .layout p {
  font-family: "Stempel-Garamond-W01-Roman";
  margin: 15px 30px;
  line-height: 22px;
}
.flipbook .layout.capital,
.flipbook .layout .no-indent {
  text-indent: 0;
}

.flipbook .layout p {
  font-family: "Stempel-Garamond-W01-Roman";
  margin: 30px 65px;
  line-height: 22px;
}

.layout hr {
  margin-top: 1.3rem;
  margin-left: auto;
  margin-right: auto;
  width: 75%;
}

.flipbook .layout select {
  font-family: "Stempel-Garamond-W01-Roman";
  font-size: 1.2em;
  margin: 10px 65px -25px 65px;
  padding: 5px;
}
```

---
