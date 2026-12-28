---
title: "55.1. Pour le traducteur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="nls.html">Support natif des langues</a></span> » <span class="breadcrumb-node">Pour le traducteur</span><div class="supported-versions">Supported Versions: <a href="../18/nls-translator.html">18</a> / <strong>17</strong> / <a href="../16/nls-translator.html">16</a> / <a href="../15/nls-translator.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="nls.html" title="Chapitre 55. Support natif des langues"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 55. Support natif des langues</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="nls.html" title="Chapitre 55. Support natif des langues"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/nls-translator.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="nls-programmer.html" title="55.2. Pour le développeur">55.2. Pour le développeur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 55\.1\. Pour le traducteur { id="NLS-TRANSLATOR" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="nls-translator.html#NLS-TRANSLATOR-REQUIREMENTS">55.1.1. Prérequis</a></span></dt><dt><span class="sect2"><a href="nls-translator.html#NLS-TRANSLATOR-CONCEPTS">55.1.2. Concepts</a></span></dt><dt><span class="sect2"><a href="nls-translator.html#NLS-TRANSLATOR-MESSAGE-CATALOGS">55.1.3. Créer et maintenir des catalogues de messages</a></span></dt><dt><span class="sect2"><a href="nls-translator.html#NLS-TRANSLATOR-EDITING-PO">55.1.4. Éditer les fichiers PO</a></span></dt></dl></div><p>
   Les programmes <span class="productname">PostgreSQL</span> (serveur et client) peuvent afficher
   leur message dans la langue préférée de l'utilisateur  --  si les messages ont été traduits.
   Créer et maintenir les ensembles de messages traduits nécessite l'aide de
   personnes parlant leur propre langue et souhaitant contribuer à
   <span class="productname">PostgreSQL</span>. Il n'est nul besoin d'être un développeur
   pour cela. Cette section explique comment apporter son aide.
  </p></div>

### 55\.1\.1\. Prérequis { id="NLS-TRANSLATOR-REQUIREMENTS" }

<div class="pgContent"><p>
    Les compétences dans sa langue d'un traducteur ne seront pas jugées  --  cette
    section concerne uniquement les outils logiciels. Théoriquement, seul un
    éditeur de texte est nécessaire. Mais ceci n'est vrai que dans le cas très
    improbable où un traducteur ne souhaiterait pas tester ses traductions des
    messages. Lors de la configuration des sources, il faudra s'assurer d'utiliser l'option
    <code class="option">--enable-nls</code>. Ceci assurera également la présence de la
    bibliothèque <span class="application">libintl</span> et du programme
    <code class="filename">msgfmt</code> dont tous les utilisateurs finaux ont indéniablement
    besoin. Pour tester son travail, il sera utile de suivre les parties pertinentes
    des instructions d'installation.
   </p><p>
    Pour commencer un nouvel effort de traduction ou pour faire un assemblage de
    catalogues de messages (décrit ci-après), il faudra installer respectivement
    les programmes <code class="filename">xgettext</code> et <code class="filename">msgmerge</code>
    dans une implémentation compatible GNU. Il est prévu dans le futur que
    <code class="filename">xgettext</code> ne soit plus nécessaire lorsqu'une distribution
    empaquetée des sources est utilisée (en travaillant à partir du Git, il
    sera toujours utile). <span class="application">GNU Gettext 0.10.36</span> ou ultérieure est
    actuellement recommandé.
   </p><p>
    Toute implémentation locale de gettext devrait être disponible avec sa
    propre documentation. Une partie en est certainement dupliquée dans ce qui suit
    mais des détails complémentaires y sont certainement disponibles.
   </p></div>

### 55\.1\.2\. Concepts { id="NLS-TRANSLATOR-CONCEPTS" }

<div class="pgContent"><p>
    Les couples de messages originaux (anglais) et de leurs (possibles)
    traductions sont conservés dans les <em class="firstterm">catalogues de
     messages</em>, un pour chaque programme (bien que des programmes liés
    puissent partager un catalogue de messages) et pour chaque langue cible. Il
    existe deux formats de fichiers pour les catalogues de messages : le
    premier est le fichier <span class="quote">« <span class="quote">PO</span> »</span> (pour "Portable Object" ou Objet Portable),
    qui est un
    fichier texte muni d'une syntaxe spéciale et que les traducteurs éditent. Le
    second est un fichier <span class="quote">« <span class="quote">MO</span> »</span> (pour "Machine Object" ou Objet Machine),
    qui est un
    fichier binaire engendré à partir du fichier PO respectif et qui est utilisé
    lorsque le programme internationalisé est exécuté. Les traducteurs ne
    s'occupent pas des fichiers MO ; en fait, quasiment personne ne s'en occupe.
   </p><p>
    L'extension du fichier de catalogue de messages est, sans surprise, soit
    <code class="filename">.po</code>, soit <code class="filename">.mo</code>. Le nom de base est
    soit le nom du programme qu'il accompagne soit la langue utilisée dans le
    fichier, suivant la situation. Ceci peut s'avérer être une source de
    confusion. Des exemples sont <code class="filename">psql.po</code> (fichier PO pour
    psql) ou <code class="filename">fr.mo</code> (fichier MO en français).
   </p><p>
    Le format du fichier PO est illustré ici :
    </p><pre class="programlisting"># commentaire

msgid "chaîne originale"
msgstr "chaîne traduite"

msgid "encore une originale"
msgstr "encore une de traduite"
"les chaînes peuvent être sur plusieurs lignes, comme ceci"

...
    </pre><p>
    Les chaînes msgid sont extraites des sources du programme. (Elles n'ont pas
    besoin de l'être mais c'est le moyen le plus commun). Les lignes msgstr sont
    initialement vides puis complétées avec les chaînes traduites. Les chaînes
    peuvent contenir des caractères d'échappement de style C et peuvent être sur
    plusieurs lignes comme le montre l'exemple ci-dessus (la ligne suivante
    doit démarrer au début de la ligne).
   </p><p>
    Le caractère # introduit un commentaire. Si une espace fine suit
    immédiatement le caractère #, c'est qu'il s'agit là d'un commentaire maintenu par le
    traducteur. On trouve aussi des commentaires automatiques qui n'ont pas d'espace
    fine suivant immédiatement le caractère #. Ils sont maintenus par les différents outils
    qui opèrent sur les fichiers PO et ont pour but d'aider le traducteur.
    </p><pre class="programlisting">#. commentaire automatique
#: fichier.c:1023
#, drapeau, drapeau
    </pre><p>
    Les commentaires du style #. sont extraits du fichier source où le message
    est utilisé. Il est possible que le développeur ait ajouté des informations
    pour le traducteur, telles que l'alignement attendu. Les commentaires #:
    indiquent l'emplacement exact où le message est utilisé dans le source. Le
    traducteur n'a pas besoin de regarder le source du programme, mais il peut
    le faire s'il subsiste un doute sur l'exactitude d'une traduction. Le commentaire #,
    contient des drapeaux décrivant le message d'une certaine façon. Il existe
    actuellement deux drapeaux : <code class="literal">fuzzy</code> est positionné si le
    message risque d'être rendu obsolète par des changements dans les
    sources. Le traducteur peut alors vérifier ceci et supprimer ce drapeau.
    Notez que les messages <span class="quote">« <span class="quote">fuzzy</span> »</span> ne sont pas accessibles à
    l'utilisateur final. L'autre drapeau est <code class="literal">c-format</code>
    indiquant que le message utilise le format de la fonction C
    <code class="function">printf</code>. Ceci signifie que la traduction devrait aussi
    être de ce format avec le même nombre et le même type de paramètres fictifs. Il
    existe des outils qui vérifient que le message est une chaîne au format
    printf et valident le drapeau c-format en conséquence.
    
   </p></div>

### 55\.1\.3\. Créer et maintenir des catalogues de messages { id="NLS-TRANSLATOR-MESSAGE-CATALOGS" }

<div class="pgContent"><p>
    OK, alors comment faire pour créer un catalogue de messages
    <span class="quote">« <span class="quote">vide</span> »</span> ? Tout d'abord, se placer dans le répertoire contenant
    le programme dont on souhaite traduire les messages. S'il existe un
    fichier <code class="filename">nls.mk</code>, alors ce programme est préparé pour la
    traduction.
   </p><p>
    S'il y a déjà des fichiers <code class="filename">.po</code>, alors quelqu'un a
    déjà réalisé des travaux de traduction. Les fichiers sont nommés
    <code class="filename"><em class="replaceable"><code>langue</code></em>.po</code>, où
    <em class="replaceable"><code>langue</code></em> est le code de langue sur deux
    caractères  (en minuscules) tel que défini par l'<a class="ulink" href="https://www.loc.gov/standards/iso639-2/php/English_list.php" target="_top">
     ISO 639-1, le code du pays composé de deux lettres en minuscule</a>,
    c'est-à-dire <code class="filename">fr.po</code> pour
    le français. S'il existe réellement un besoin pour plus d'une
    traduction par langue, alors les fichiers peuvent être renommés
    <code class="filename"><em class="replaceable"><code>langue</code></em>_<em class="replaceable"><code>region</code></em>.po</code>
    où <em class="replaceable"><code>region</code></em> est le code de langue sur deux
    caractères (en majuscules), tel que défini par l'<a class="ulink" href="https://www.iso.org/iso/country_names_and_code_elements" target="_top">ISO 3166-1,
     le code du pays sur deux lettres en majuscule</a>,
    c'est-à-dire <code class="filename">pt_BR.po</code> pour le portugais du Brésil. Si vous
    trouvez la langue que vous souhaitez, vous pouvez commencer à travailler
    sur ce fichier.
   </p><p>
    Pour commencer une nouvelle traduction, il faudra préalablement exécuter la
    commande :
    </p><pre class="programlisting">make init-po
    </pre><p>
    Ceci créera un fichier
    <code class="filename"><em class="replaceable"><code>nomprog</code></em>.pot</code>.
    (<code class="filename">.pot</code> pour le distinguer des fichiers PO qui sont
    <span class="quote">« <span class="quote">en production</span> »</span>. Le <code class="literal">T</code> signifie
    <span class="quote">« <span class="quote">template</span> »</span> (NdT : modèle en anglais).
    On copiera ce fichier sous le nom
    <code class="filename"><em class="replaceable"><code>langue</code></em>.po</code>. On peut alors l'éditer.
    Pour faire savoir qu'une nouvelle langue est disponible, il faut également éditer
    le fichier <code class="filename">po/LINGUAS</code> et y ajouter le code de la langue (ou de
    la langue et du pays) à côté des langues déjà listées :
    </p><pre class="programlisting">de fr</pre><p>
    (d'autres langues peuvent apparaître, bien entendu).
   </p><p>
    À mesure que le programme ou la bibliothèque change, des messages peuvent
    être modifiés ou ajoutés par les développeurs. Dans ce cas, il n'est pas nécessaire
    de tout recommencer depuis le début. À la place, on lancera la commande :
    </p><pre class="programlisting">make update-po
    </pre><p>
    qui créera un nouveau catalogue de messages vides (le fichier pot avec
    lequel la traduction a été initiée) et le fusionnera avec les fichiers PO existants.
    Si l'algorithme de fusion a une incertitude sur un message particulier,
    il le marquera <span class="quote">« <span class="quote">fuzzy</span> »</span> comme expliqué ci-dessus. Le nouveau
    fichier PO est sauvegardé avec l'extension <code class="filename">.po.new</code>.
   </p></div>

### 55\.1\.4\. Éditer les fichiers PO { id="NLS-TRANSLATOR-EDITING-PO" }

<div class="pgContent"><p>
    Les fichiers PO sont éditables avec un éditeur de texte standard.
    Il existe aussi plusieurs éditeurs spécialisés pour les fichiers PO. Ils
    aident ce travail en apportant quelques fonctionnalités spécifiques pour
    la traduction.
    Il existe, ce qui n'est pas surprenant, un mode PO pour Emacs, que
    peut se révéler utile).
   </p><p>
    Le traducteur doit seulement changer l'aire entre les guillemets après
    la directive msgstr, ajouter des commentaires, et modifier le drapeau fuzzy.
   </p><p>
    Les fichiers PO n'ont pas besoin d'être entièrement remplis. Le logiciel
    retournera automatiquement à la chaîne originale si une traduction n'est pas
    disponible ou est laissée vide. Soumettre des traductions incomplètes pour les
    inclure dans l'arborescence des sources n'est pas un problème ; cela permet à d'autres
    personnes de récupérer le travail commencé pour le continuer. Néanmoins,
    les traducteurs sont encouragés à donner une haute priorité à la suppression
    des entrées fuzzy après avoir fait une fusion. Les entrées fuzzy ne
    seront pas installées ; elles servent seulement de référence à ce qui
    pourrait être une bonne traduction.
   </p><p>
    Certaines choses sont à garder à l'esprit lors de l'édition des
    traductions :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       S'assurer que si la chaîne originale se termine par un retour chariot, la
       traduction le fasse bien aussi. De même pour les tabulations, etc.
      </p></li><li class="listitem"><p>
       Si la chaîne originale est une chaîne au format <code class="function">printf</code>, la
       traduction doit l'être aussi. La traduction doit également avoir les
       même spécificateurs de format et dans le même ordre. Quelquefois, les
       règles naturelles de la langue rendent cela impossible ou tout au moins
       difficile. Dans ce cas, il est possible de modifier les spécificateurs de format
       de la façon suivante :
       </p><pre class="programlisting">msgstr "Die Datei %2$s hat %1$u Zeichen."
       </pre><p>
       Le premier paramètre fictif sera alors utilisé par le deuxième argument de la
       liste. Le <code class="literal"><em class="replaceable"><code>chiffre</code></em>$</code> a
       besoin de suivre immédiatement le %, avant tout autre manipulateur de
       format (cette fonctionnalité existe réellement dans la famille des
       fonctions <code class="function">printf</code>, mais elle est peu connue, n'ayant
       que peu d'utilité en dehors de l'internationalisation des messages).
      </p></li><li class="listitem"><p>
       Si la chaîne originale contient une erreur linguistique, on pourra la rapporter
       (ou la corriger soi-même dans le source du programme) et la traduire
       normalement. La chaîne corrigée peut être fusionnée lorsque les
       programmes sources auront été mis à jour. Si la chaîne originale contient
       une erreur factuelle, on la rapportera (ou la corrigera soi-même) mais on
       ne la traduira pas. À la place, on marquera la chaîne avec un commentaire
       dans le fichier PO.
      </p></li><li class="listitem"><p>
       Maintenir le style et le ton de la chaîne originale. En particulier, les
       messages qui ne sont pas des phrases (<code class="literal">cannot
        open file %s</code>, soit <code class="literal">ne peut pas ouvrir le fichier
        %s</code>) ne devraient probablement pas commencer avec une lettre
       capitale (si votre langue distingue la casse des lettres) ou finir avec
       un point (si votre langue utilise des marques de ponctuation). Lire <a class="xref" href="error-style-guide.html" title="54.3. Guide de style des messages d'erreur">Section 54.3</a> peut aider.
      </p></li><li class="listitem"><p>
       Lorsque la signification d'un message n'est pas connue ou s'il est ambigu,
       on pourra demander sa signification sur la liste de diffusion des développeurs.
       Il est possible qu'un anglophone puisse aussi ne pas le comprendre ou le
       trouver ambigu. Il est alors préférable d'améliorer le message.
      </p></li></ul></div><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="nls.html" title="Chapitre 55. Support natif des langues"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 55. Support natif des langues</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="nls.html" title="Chapitre 55. Support natif des langues"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/nls-translator.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="nls-programmer.html" title="55.2. Pour le développeur">55.2. Pour le développeur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/nls-translator.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/nls.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
