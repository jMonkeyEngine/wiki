# jMonkeyEngine SDK: Code Editor and Palette

The Source Code Editor is the central part of the jMonkeyEngine SDK. This documentation shows you how to make the most of the jMonkeyEngine SDK’s assistive features.

!!! tip
    Since the jMonkeyEngine SDK is based on the NetBeans IDE and the NetBeans Platform, you can learn about certain jMonkeyEngine SDK features by reading the corresponding NetBeans IDE tutorials (in the “see also” links).

## Code Completion and Code Generation

While typing Java code in the source code editor, you will see popups that help you to write more quickly by completing keywords, and generating code snippets. Additionally, they will let you see the javadoc for the classes you are working with.

<img src="../../../reference-assets/sdk/_images/netbeans_code_completion.png" alt="netbeans_code_completion.png" />

**Code Completion**

- Complete keyword / method / variable: <span class="kbd">Ctrl</span>+<span class="kbd">Space</span>  
  Alternatively you can also use <span class="kbd">Ctrl</span>+<span class="kbd">\\</span>

  - Customize Code Completion options: **Tools**  **Options**  **Editor**  **Code Completion**

- Show expected parameters of this method in a tooltip: <span class="kbd">Ctrl</span>+<span class="kbd">P</span>

- Complete any string (even non-Java) that has been used before: <span class="kbd">Shift</span>+<span class="kbd">Ctrl</span>+<span class="kbd">K</span>

**Code Generation**

- Auto-fix import statements: <span class="kbd">Ctrl</span>+<span class="kbd">Shift</span>+<span class="kbd">I</span>

- Auto-generate getters/setters, try/catch, equals/hashCode: <span class="kbd">Alt</span>+<span class="kbd">Insert</span>

  - Customize code completion: Choose **Tools**  **Options**  **Editor**  **Code Completion**

- Auto-generate common code snippets such as loops, declarations, println, by typing the **template name** + <span class="kbd">Tab</span>

  - Customize code templates: Choose **Tools**  **Options**  **Editor**  **Code Templates**

- Rename, move, or introduce methods, fields, and variables, without breaking the project: **Refactoring menu**

## Semantic and Syntactic Coloring

<img src="../../../reference-assets/sdk/_images/jmonkeyplatform-docu-5.png" width="421" height="298" alt="jmonkeyplatform-docu-5.png" />

The text color in the editor gives you important hints how the compiler will interpret what you typed, even before you compiled it.

Examples:

- Java keywords are **blue**, variables and fields are **green**, parameters are **orange**.

- ~~Strikethrough~~ means deprecated method or field.

- <u>Gray underline</u> means unused variable or method.

- Place the caret in a method or variable and all its occurrences are marked **tan**.

- Place the caret in a method’s return type to highlight all exit points

- and many more…

To customize Colors and indentation:

- **Tools**  **Options**  **Editor**  **Formatting**

- **Tools**  **Options**  **Fonts and Colors**

## Editor Hints and Quick Fixes (a.k.a. Lightbulbs)

Editor hints and quick fixes show as lightbulbs along the left edge of the editor. They point out warnings and errors, and often propose useful solutions!

- Execute a quick fix: Place the caret in the line next to the lightbulb and press <span class="kbd">Alt</span>+<span class="kbd">Enter</span> (or click the lightbulb)

  - Customize hints: Choose **Tools**  **Options**  **Editor**  **Hints**

## Javadoc

- Place the caret above a method or a class that has no Javadoc, type

  ```html
  /**
  ```

  and press Enter: The editor generates skeleton code for a Javadoc comment.

- **RMB** click the project in the Projects window and choose Generate Javadoc.

- **RMB** click a file and choose **Tools**  **Analyze Javadoc**

To display a javadoc popup in the editor, place the caret in a line and press <span class="kbd">Ctrl</span>+<span class="kbd">Space</span> (Alternatively use <span class="kbd">Ctrl</span>+<span class="kbd">\\</span>).

- If the javadoc popup doesn’t work, make certain that

  - You have the Java JDK documentation installed and set up: **Tools**  **Java Platforms**

  - You downloaded and set up javadoc for third-party libraries: **Project properties**  **Libraries**  **Edit**

## Navigating the jME3 Source

When the JavaDoc does not deliver enough information, you can have a look at the source of every method or object of jME3 that you use. Just **RMB** click the variable or method, select **Navigate**  **Go to source** and an editor will open showing you the source file of jME3.

## Palette

<img src="../../../reference-assets/sdk/_images/jmonkeyplatform-docu-4.png" width="421" height="298" alt="jmonkeyplatform-docu-4.png" />

Choose **Windows**  **Palette** to open the context-sensitive Palette. The jMonkeyEngine SDK provides you with jme3 code snippets here that you can drag and drop into your source files.

- Examples: Node and Model creation code snippets.

!!! tip
    Choose **Tools**  **Add to Palette** from the menu to add your own code snippets to the Palette. (not available yet in beta build)

## Keyboard Shortcuts

Keyboard Shortcuts save you time when when you need to repeat common actions such as Build&Run or navigation to files.

- Go to File: <span class="kbd">Alt</span>+<span class="kbd">Shift</span>+<span class="kbd">O</span>

- Go to Type: <span class="kbd">Ctrl</span>+<span class="kbd">O</span>

- Open in Projects / Files / Favorites window: <span class="kbd">Ctrl</span>+<span class="kbd">Shift</span>+<span class="kbd">1</span>/ <span class="kbd">2</span> / <span class="kbd">3</span>

- Build&Run the main class of the Project: <span class="kbd">F6</span>

- Run the open file: <span class="kbd">Shift</span>+<span class="kbd">F6</span>

- Switch to Editor / Projects / Files / Navigator: <span class="kbd">Ctrl</span>+<span class="kbd">0</span> /<span class="kbd">1</span> / <span class="kbd">3</span> / <span class="kbd">7</span>

- Indent code: <span class="kbd">Ctrl</span>+<span class="kbd">Shift</span>+<span class="kbd">F</span>

By default, jMonkeyEngine uses the same [Editor Shortcuts](http://netbeans.org/project_downloads/www/shortcuts-6.5.pdf) as the NetBeans IDE, but you can also switch to an Eclipse Keymap, or create your own set.

- Customize keyboard shortcuts: **Tools**  **Options**  **Keymap**

## Tips and Tricks

- To browse the physical file structure of your project, use the Files window: <span class="kbd">Ctrl</span>+<span class="kbd">2</span>

- To open a file that is not part of a Java project, add it to the Favorites window: <span class="kbd">Ctrl</span>+<span class="kbd">3</span>

- If you cannot find a particular menu item or option panel, use the IDE Search box in the top right! <span class="kbd">Ctrl</span>+<span class="kbd">i</span>

- If a code block, class, or javadoc is quite long and you don’t want to scroll over it, click the **+/-** signs to collapse (fold) the code block temporarily.

- Press <span class="kbd">F1</span> for Help

------------------------------------------------------------------------

See also

- [Code Assistance](http://netbeans.org/kb/docs/java/editor-codereference.html)
