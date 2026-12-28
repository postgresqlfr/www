---
title: "9.4. Fonctions et opérateurs sur des chaînes de caractères"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs sur des chaînes de caractères</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/functions-string.html">17</a> / <a href="../16/functions-string.html">16</a> / <a href="../15/functions-string.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-math.html" title="9.3. Fonctions et opérateurs mathématiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.3. Fonctions et opérateurs mathématiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-string.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-binarystring.html" title="9.5. Fonctions et opérateurs pour les chaînes binaires">9.5. Fonctions et opérateurs pour les chaînes binaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.4\. Fonctions et opérateurs sur des chaînes de caractères { id="FUNCTIONS-STRING" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-string.html#FUNCTIONS-STRING-FORMAT">9.4.1. <code class="function">format</code></a></span></dt></dl></div><p>
  Cette section décrit les fonctions et opérateurs pour l'examen et la
  manipulation de valeurs de type chaîne de caractères. Dans ce contexte,
  les chaînes incluent les valeurs de type <code class="type">character</code>,
  <code class="type">character varying</code> et <code class="type">text</code>. Sauf note explicite,
  ces fonctions et opérateurs sont déclarés comme acceptant et renvoyant le
  type <code class="type">text</code>. Ils accepteront directement des arguments de type
  <code class="type">character varying</code>. Les valeurs de type <code class="type">character</code>
  seront converties en <code class="type">text</code> avant que la fonction ou
  l'opérateur ne soit exécuté, résultant en une suppression des espaces en
  fin de la valeur de type <code class="type">character</code>.
 </p><p>
  Le standard <acronym class="acronym">SQL</acronym> définit certaines fonctions de chaîne
  de caractères comme utilisant des mots clés plutôt que des virgules pour
  séparer les arguments. Les détails sont disponibles dans <a class="xref" href="functions-string.html#FUNCTIONS-STRING-SQL" title="Tableau 9.9. Fonctions et opérateurs SQL pour les chaînes de caractères">Tableau 9.9</a>. <span class="productname">PostgreSQL</span>
  fournit aussi des versions de ces fonctions qui utilisent la syntaxe
  d'appel de fonctions standards (voir <a class="xref" href="functions-string.html#FUNCTIONS-STRING-OTHER" title="Tableau 9.10. Autres fonctions et opérateurs pour les chaînes de caractères">Tableau 9.10</a>).
 </p><div class="note"><h3 class="title">Note</h3><p>
   L'opérateur de concaténation (<code class="literal">||</code>) acceptera
   les entrées qui ne sont pas de type chaîne, tant qu’au moins une entrée est de type chaîne,
   comme indiqué dans <a class="xref" href="functions-string.html#FUNCTIONS-STRING-SQL" title="Tableau 9.9. Fonctions et opérateurs SQL pour les chaînes de caractères">Tableau 9.9</a>. Dans d'autres cas, le fait d'ajouter
   une conversion explicite en <code class="type">text</code> peut faire accepter les entrées qui ne sont pas
   de type chaîne.
  </p></div><div class="table" id="FUNCTIONS-STRING-SQL"><p class="title"><strong>Tableau 9.9. Fonctions et opérateurs <acronym class="acronym">SQL</acronym> pour les chaînes de
   caractères</strong></p><div class="table-contents"><table class="table" summary="Fonctions et opérateurs SQL pour les chaînes de&#10;   caractères" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction/Opérateur
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.1.1.1.1" class="indexterm"></a>
       <code class="type">text</code> <code class="literal">||</code> <code class="type">text</code>
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Concatène deux chaînes de caractères.
      </p>
      <p>
       <code class="literal">'Post' || 'greSQL'</code>
       → <code class="returnvalue">PostgreSQL</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.5.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">btrim</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>
      [<span class="optional">, <em class="parameter"><code>characters</code></em> <code class="type">text</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Supprime la plus longue chaîne contenant seulement les caractères
      compris dans <em class="parameter"><code>characters</code></em> (un espace par défaut)
      au début et à la fin de <em class="parameter"><code>string</code></em>.
     </p>
     <p>
      <code class="literal">btrim('xyxtrimyyx', 'xyz')</code>
      → <code class="returnvalue">trim</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">text</code> <code class="literal">||</code> <code class="type">anynonarray</code>
       → <code class="returnvalue">text</code>
      </p>
      <p class="func_signature">
       <code class="type">anynonarray</code> <code class="literal">||</code> <code class="type">text</code>
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit l'argument qui n'est pas une chaîne de caractère en texte,
       puis concatène les deux chapines. (L'argument qui n'est pas une chaîne
       ne peut pas être un tableau car cela causerait une ambiguité avec les
       opérateurs <code class="literal">||</code> pour les tableaux. Si vous voulez
       concaténer l'équivalent texte d'un tableau, vous devez préalablement
       le convertir explicitement vers le type <code class="type">text</code>.)
      </p>
      <p>
       <code class="literal">'Valeur: ' || 42</code>
       → <code class="returnvalue">Valeur: 42</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.4.1.1.1" class="indexterm"></a>
       <a id="id-1.5.8.10.5.2.2.4.1.1.2" class="indexterm"></a>
       <code class="type">text</code> <code class="literal">IS</code> [<span class="optional"><code class="literal">NOT</code></span>] [<span class="optional"><em class="parameter"><code>form</code></em></span>] <code class="literal">NORMALIZED</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Vérifie si la chaîne est dans la forme de normalisation Unicode
       précisée. Le mot clé optionnel <em class="parameter"><code>form</code></em> indique la
       forme : <code class="literal">NFC</code> (valeur par défaut),
       <code class="literal">NFD</code>, <code class="literal">NFKC</code> ou
       <code class="literal">NFKD</code>. Cette expression peut seulement être utilisée
       quand l'encodage serveur est <code class="literal">UTF8</code>. Il faut noter
       que la vérification de la normalisation en utilisant cette expression
       est généralement plus rapide que de normaliser des chaînes déjà
       normalisées.
      </p>
      <p>
       <code class="literal">U&amp;'\0061\0308bc' IS NFD NORMALIZED</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">bit_length</code> ( <code class="type">text</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de bits dans la chaîne de caractères (8
       fois la valeur de <code class="function">octet_length</code>).
      </p>
      <p>
       <code class="literal">bit_length('jose')</code>
       → <code class="returnvalue">32</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.6.1.1.1" class="indexterm"></a>
       <a id="id-1.5.8.10.5.2.2.6.1.1.2" class="indexterm"></a>
       <a id="id-1.5.8.10.5.2.2.6.1.1.3" class="indexterm"></a>
       <code class="function">char_length</code> ( <code class="type">text</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.6.1.2.1" class="indexterm"></a>
       <code class="function">character_length</code> ( <code class="type">text</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de caractères dans la chaîne.
      </p>
      <p>
       <code class="literal">char_length('josé')</code>
       → <code class="returnvalue">4</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="FUNCTION-LOWER" class="indexterm"></a>
       <code class="function">lower</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit la chaîne en minuscule, suivant les règles de la locale de
       la base de données.
      </p>
      <p>
       <code class="literal">lower('TOM')</code>
       → <code class="returnvalue">tom</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.5.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">lpad</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
      <em class="parameter"><code>length</code></em> <code class="type">integer</code>
      [<span class="optional">, <em class="parameter"><code>fill</code></em> <code class="type">text</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Étend la chaîne <em class="parameter"><code>string</code></em> à la longueur
      <em class="parameter"><code>length</code></em> en ajoutant les caractères de la chaîne
      <em class="parameter"><code>fill</code></em> (un espace par défaut). Si la chaîne
      <em class="parameter"><code>string</code></em> est déjà plus longue que
      <em class="parameter"><code>length</code></em>, alors elle est tronquée (à partir de la
      droite).
     </p>
     <p>
      <code class="literal">lpad('hi', 5, 'xy')</code>
      → <code class="returnvalue">xyxhi</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.5.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">ltrim</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>
      [<span class="optional">, <em class="parameter"><code>characters</code></em> <code class="type">text</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Supprime la chaîne la plus longue contenant seulement les caractères
      dans <em class="parameter"><code>characters</code></em> (un espace par défaut) à partir
      du début de <em class="parameter"><code>string</code></em>.
     </p>
     <p>
      <code class="literal">ltrim('zzzytest', 'xyz')</code>
      → <code class="returnvalue">test</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="FUNCTION-NORMALIZE" class="indexterm"></a>
       <a id="id-1.5.8.10.5.2.2.10.1.1.2" class="indexterm"></a>
       <code class="function">normalize</code> ( <code class="type">text</code>
       [<span class="optional">, <em class="parameter"><code>form</code></em> </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit la chaîne vers la forme de normalisation Unicode précisée.
       Le mot clé optionnel <em class="parameter"><code>form</code></em> indique la
       forme : <code class="literal">NFC</code> (valeur par défaut),
       <code class="literal">NFD</code>, <code class="literal">NFKC</code> ou
       <code class="literal">NFKD</code>. Cette fonction peut seulement être utilisée
       quand l'encodage serveur est <code class="literal">UTF8</code>.
      </p>
      <p>
       <code class="literal">normalize(U&amp;'\0061\0308bc', NFC)</code>
       → <code class="returnvalue">U&amp;'\00E4bc'</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.11.1.1.1" class="indexterm"></a>
       <code class="function">octet_length</code> ( <code class="type">text</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'octets dans la chaîne.
      </p>
      <p>
       <code class="literal">octet_length('josé')</code>
       → <code class="returnvalue">5</code> (if server encoding is UTF8)
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.12.1.1.1" class="indexterm"></a>
       <code class="function">octet_length</code> ( <code class="type">character</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'octets dans la chaîne. Comme cette version de la
       fonction accepte directement le type <code class="type">character</code>, il ne
       supprimera pas les espaces en fin de chaîne.
      </p>
      <p>
       <code class="literal">octet_length('abc '::character(4))</code>
       → <code class="returnvalue">4</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.13.1.1.1" class="indexterm"></a>
       <code class="function">overlay</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code> <code class="literal">PLACING</code> <em class="parameter"><code>newsubstring</code></em> <code class="type">text</code> <code class="literal">FROM</code> <em class="parameter"><code>start</code></em> <code class="type">integer</code> [<span class="optional"> <code class="literal">FOR</code> <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Remplace la sous-chaîne de <em class="parameter"><code>string</code></em> qui commence
       au <em class="parameter"><code>start</code></em>-ième caractère et continue pendant
       <em class="parameter"><code>count</code></em> caractères avec
       <em class="parameter"><code>newsubstring</code></em>. Si <em class="parameter"><code>count</code></em>
       est omis, sa valeur par défaut est la longueur de la chaîne
       <em class="parameter"><code>newsubstring</code></em>.
      </p>
      <p>
       <code class="literal">overlay('Txxxxas' placing 'hom' from 2 for 4)</code>
       → <code class="returnvalue">Thomas</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.14.1.1.1" class="indexterm"></a>
       <code class="function">position</code> ( <em class="parameter"><code>substring</code></em> <code class="type">text</code> <code class="literal">IN</code> <em class="parameter"><code>string</code></em> <code class="type">text</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le premier index de début de la chaîne <em class="parameter"><code>substring</code></em>
       dans <em class="parameter"><code>string</code></em>, ou zéro si elle n'est pas
       présente.
      </p>
      <p>
       <code class="literal">position('om' in 'Thomas')</code>
       → <code class="returnvalue">3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.5.2.2.15.1.1.1" class="indexterm"></a>
      <code class="function">rpad</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
      <em class="parameter"><code>length</code></em> <code class="type">integer</code>
      [<span class="optional">, <em class="parameter"><code>fill</code></em> <code class="type">text</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Étend <em class="parameter"><code>string</code></em> à la longueur
      <em class="parameter"><code>length</code></em> en ajoutant les caractères
      <em class="parameter"><code>fill</code></em> (un espace par défaut). Si
      <em class="parameter"><code>string</code></em> est déjà plus long que
      <em class="parameter"><code>length</code></em>, alors elle est tronquée.
     </p>
     <p>
      <code class="literal">rpad('hi', 5, 'xy')</code>
      → <code class="returnvalue">hixyx</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.5.2.2.16.1.1.1" class="indexterm"></a>
      <code class="function">rtrim</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>
       [<span class="optional">, <em class="parameter"><code>characters</code></em> <code class="type">text</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Supprime la plus longue chaîne contenant seulement les caractères
      compris dans <em class="parameter"><code>characters</code></em> (un espace par défaut)
      à partir de la fin de <em class="parameter"><code>string</code></em>.
     </p>
     <p>
      <code class="literal">rtrim('testxxzx', 'xyz')</code>
      → <code class="returnvalue">test</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.17.1.1.1" class="indexterm"></a>
       <code class="function">substring</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code> [<span class="optional"> <code class="literal">FROM</code> <em class="parameter"><code>start</code></em> <code class="type">integer</code> </span>] [<span class="optional"> <code class="literal">FOR</code> <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Extrait la sous-chaîne de <em class="parameter"><code>string</code></em> commençant au
       <em class="parameter"><code>start</code></em>-ième caractère s'il est spécifié, et
       arrêtant après <em class="parameter"><code>count</code></em> caractère s'il est
       spécifié. Il est nécessaire de fournir au moins un des deux arguments,
       <em class="parameter"><code>start</code></em> et <em class="parameter"><code>count</code></em>.
      </p>
      <p>
       <code class="literal">substring('Thomas' from 2 for 3)</code>
       → <code class="returnvalue">hom</code>
      </p>
      <p>
       <code class="literal">substring('Thomas' from 3)</code>
       → <code class="returnvalue">omas</code>
      </p>
      <p>
       <code class="literal">substring('Thomas' for 2)</code>
       → <code class="returnvalue">Th</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">substring</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code> <code class="literal">FROM</code> <em class="parameter"><code>pattern</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Extrait la première sous-chaîne correspondant à une expression rationnelle
       POSIX ; voir <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">substring('Thomas' from '...$')</code>
       → <code class="returnvalue">mas</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">substring</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code> <code class="literal">SIMILAR</code> <em class="parameter"><code>pattern</code></em> <code class="type">text</code> <code class="literal">ESCAPE</code> <em class="parameter"><code>escape</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p class="func_signature">
       <code class="function">substring</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code> <code class="literal">FROM</code> <em class="parameter"><code>pattern</code></em> <code class="type">text</code> <code class="literal">FOR</code> <em class="parameter"><code>escape</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Extrait la première sous-chaîne correspondant à l'expression rationnelle
       <acronym class="acronym">SQL</acronym> ; voir <a class="xref" href="functions-matching.html#FUNCTIONS-SIMILARTO-REGEXP" title="9.7.2. Expressions rationnelles pour SIMILAR TO">Section 9.7.2</a>. La première forme a été spécifiée
       depuis SQL:2003 ; la seconde forme n'existe que dans SQL:1999 et
       doit être considérée comme obsolète.
      </p>
      <p>
       <code class="literal">substring('Thomas' similar '%#"o_a#"_' for '#')</code>
       → <code class="returnvalue">oma</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.20.1.1.1" class="indexterm"></a>
       <code class="function">trim</code> ( [<span class="optional"> <code class="literal">LEADING</code> | <code class="literal">TRAILING</code> | <code class="literal">BOTH</code> </span>]
       [<span class="optional"> <em class="parameter"><code>characters</code></em> <code class="type">text</code> </span>] <code class="literal">FROM</code>
       <em class="parameter"><code>string</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Supprime la chaîne la plus longue contenant seulement des caractères
       parmi <em class="parameter"><code>characters</code></em> (un espace par défaut) à
       partir du début, de la fin ou des deux bouts (<code class="literal">BOTH</code>
       est la valeur par défaut) de <em class="parameter"><code>string</code></em>.
      </p>
      <p>
       <code class="literal">trim(both 'xyz' from 'yxTomxx')</code>
       → <code class="returnvalue">Tom</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">trim</code> ( [<span class="optional"> <code class="literal">LEADING</code> | <code class="literal">TRAILING</code> | <code class="literal">BOTH</code> </span>] [<span class="optional"> <code class="literal">FROM</code> </span>]
       <em class="parameter"><code>string</code></em> <code class="type">text</code> [<span class="optional">,
        <em class="parameter"><code>characters</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Ceci est la syntaxe non standard pour <code class="function">trim()</code>.
      </p>
      <p>
       <code class="literal">trim(both from 'yxTomxx', 'xyz')</code>
       → <code class="returnvalue">Tom</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.5.2.2.22.1.1.1" class="indexterm"></a>
      <code class="function">unicode_assigned</code> ( <code class="type">text</code> )
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Renvoie <code class="literal">true</code> si tous les caractères de la chaîne
      sont des points de code Unicode assignés ; <code class="literal">false</code>
      sinon. Cette fonction peut seulement être utilisée quand l'encodage du
      serveur est <code class="literal">UTF8</code>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.5.2.2.23.1.1.1" class="indexterm"></a>
       <code class="function">upper</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit la chaîne en majuscule, suivant les règles de la locale de
       la base de données.
      </p>
      <p>
       <code class="literal">upper('tom')</code>
       → <code class="returnvalue">TOM</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  Des fonctions et opérateurs supplémentaires de manipulation des chaînes de
  caractères sont disponibles et listées dans <a class="xref" href="functions-string.html#FUNCTIONS-STRING-OTHER" title="Tableau 9.10. Autres fonctions et opérateurs pour les chaînes de caractères">Tableau 9.10</a>.  Certaines sont utilisées en interne pour
  implémenter les fonctions de chaîne du standard <acronym class="acronym">SQL</acronym> listées
  dans <a class="xref" href="functions-string.html#FUNCTIONS-STRING-SQL" title="Tableau 9.9. Fonctions et opérateurs SQL pour les chaînes de caractères">Tableau 9.9</a>.  Il existe aussi des opérateurs
  de correspondance de motif, décrits dans <a class="xref" href="functions-matching.html" title="9.7. Correspondance de motif">Section 9.7</a>,
  et des opérateurs operators de recherche plein texte, décrits dans <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a>.
 </p><div class="table" id="FUNCTIONS-STRING-OTHER"><p class="title"><strong>Tableau 9.10. Autres fonctions et opérateurs pour les chaînes de caractères</strong></p><div class="table-contents"><table class="table" summary="Autres fonctions et opérateurs pour les chaînes de caractères" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction / Opérateur
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.7.2.2.1.1.1.1" class="indexterm"></a>
      <code class="type">text</code> <code class="literal">^@</code> <code class="type">text</code>
      → <code class="returnvalue">boolean</code>
     </p>
     <p>
      Renvoie true si la première chaîne commence avec la deuxième chaîne
      (équivalent à la fonction <code class="function">starts_with()</code>).
     </p>
     <p>
      <code class="literal">'alphabet' ^@ 'alph'</code>
      → <code class="returnvalue">t</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">ascii</code> ( <code class="type">text</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le code numérique du premier caractère de l'argument. Dans
       l'encodage <acronym class="acronym">UTF8</acronym>, renvoie le point code Unicode du
       caractère. Dans les autres encodages multioctets, l'argument doit être
       un caractère <acronym class="acronym">ASCII</acronym>.
      </p>
      <p>
       <code class="literal">ascii('x')</code>
       → <code class="returnvalue">120</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.3.1.1.1" class="indexterm"></a>
       <code class="function">chr</code> ( <code class="type">integer</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie le caractère avec le code donné. Dans l'encodage
       <acronym class="acronym">UTF8</acronym>, l'argument est traité qu'un point code
       Unicode. Dans les autres encodages multi-octets, l'argument doit
       désigner un caractère <acronym class="acronym">ASCII</acronym>.
       <code class="literal">chr(0)</code> est interdit parce que les types de données
       texte ne peuvent pas enregistrer ce caractère.
      </p>
      <p>
       <code class="literal">chr(65)</code>
       → <code class="returnvalue">A</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.4.1.1.1" class="indexterm"></a>
       <code class="function">concat</code> ( <em class="parameter"><code>val1</code></em> <code class="type">"any"</code>
       [<span class="optional">, <em class="parameter"><code>val2</code></em> <code class="type">"any"</code> [<span class="optional">, ...</span>] </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Concatène les représentations textuelles de tous les arguments. Les
       arguments NULL sont ignorés.
      </p>
      <p>
       <code class="literal">concat('abcde', 2, NULL, 22)</code>
       → <code class="returnvalue">abcde222</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">concat_ws</code> ( <em class="parameter"><code>sep</code></em> <code class="type">text</code>,
       <em class="parameter"><code>val1</code></em> <code class="type">"any"</code>
       [<span class="optional">, <em class="parameter"><code>val2</code></em> <code class="type">"any"</code> [<span class="optional">, ...</span>] </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Concatène tous les arguments sauf le premier, avec des séparateurs. Le
       premier argument est utilisé comme séparateur, et ne doit pas valoir
       NULL. Les autres arguments NULL sont ignorés.
      </p>
      <p>
       <code class="literal">concat_ws(',', 'abcde', 2, NULL, 22)</code>
       → <code class="returnvalue">abcde,2,22</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.6.1.1.1" class="indexterm"></a>
       <code class="function">format</code> ( <em class="parameter"><code>formatstr</code></em> <code class="type">text</code>
       [<span class="optional">, <em class="parameter"><code>formatarg</code></em> <code class="type">"any"</code> [<span class="optional">, ...</span>] </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Formate les arguments suivant une chaîne de formatage ; voir
       <a class="xref" href="functions-string.html#FUNCTIONS-STRING-FORMAT" title="9.4.1. format">Section 9.4.1</a>. Cette fonction est
       similaire à la fonction C <code class="function">sprintf</code>.
      </p>
      <p>
       <code class="literal">format('Hello %s, %1$s', 'World')</code>
       → <code class="returnvalue">Hello World, World</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.7.1.1.1" class="indexterm"></a>
       <code class="function">initcap</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit la première lettre de chaque mot en majuscule et le reste en
       minuscule. Les mots sont des séquences de caractères alpha-numériques
       séparées par des caractères non alpha-numériques.
      </p>
      <p>
       <code class="literal">initcap('hi THOMAS')</code>
       → <code class="returnvalue">Hi Thomas</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.7.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">casefold</code> ( <code class="type">text</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Réalise un changement de casse de la chaîne en entrée suivant la
      collation. Ce changement de casse est similaire à une conversion mais
      le but de ce changement est de faciliter les correspondances insensibles
      à la casse, alors que la but d'une conversion de casse est de convertir
      vers une forme de casse particulière. Cette fonction peut seulement être
      utilisée quand l'encodage du serveur est <code class="literal">UTF8</code>.
     </p>
     <p>
      D'ordinaire, le changement de casse convertit simplement en minuscules,
      mais il peut y avoir des exceptions suivant la collation. Par exemple,
      certains caractères ont plus de deux variantes de minuscules, ou se
      changent en majuscule.
     </p>
     <p>
      Le changement de casse peut modifier la longueur de la chaîne. Par
      exemple, avec la collation <code class="literal">PG_UNICODE_FAST</code>,
      <code class="literal">ß</code> (U+00DF) se tranforme en
      <code class="literal">ss</code>.
     </p>
     <p>
      <code class="function">casefold</code> peut être utilisé pour le
      <span class="foreignphrase"><em class="foreignphrase">Unicode Default Caseless Matching</em></span>. Cela
      ne préserve pas toujours la forme normalisée de la chaîne en entrée
      (voir <a class="xref" href="functions-string.html#FUNCTION-NORMALIZE">normalize</a>).
     </p>
     <p>
      Le fournisseur <code class="literal">libc</code> n'accepte pas ce traitement de
      chaîne, donc <code class="function">casefold</code> est identique à <a class="xref" href="functions-string.html#FUNCTION-LOWER">lower</a>.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.9.1.1.1" class="indexterm"></a>
       <code class="function">left</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie les <em class="parameter"><code>n</code></em> premiers caractères de la chaîne.
       Si <em class="parameter"><code>n</code></em> est négatif, renvoie tous les caractères
       sauf les |<em class="parameter"><code>n</code></em>| derniers.
      </p>
      <p>
       <code class="literal">left('abcde', 2)</code>
       → <code class="returnvalue">ab</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.10.1.1.1" class="indexterm"></a>
       <code class="function">length</code> ( <code class="type">text</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de caractères dans la chaîne.
      </p>
      <p>
       <code class="literal">length('jose')</code>
       → <code class="returnvalue">4</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.11.1.1.1" class="indexterm"></a>
       <code class="function">md5</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Calcule le <a class="link" href="functions-binarystring.html#FUNCTIONS-HASH-NOTE">hachage</a> MD5 de
       l'argument, le résultat étant écrit en hexadécimal.
      </p>
      <p>
       <code class="literal">md5('abc')</code>
       → <code class="returnvalue">900150983cd24fb0​d6963f7d28e17f72</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.12.1.1.1" class="indexterm"></a>
       <code class="function">parse_ident</code> ( <em class="parameter"><code>qualified_identifier</code></em> <code class="type">text</code>
       [<span class="optional">, <em class="parameter"><code>strict_mode</code></em> <code class="type">boolean</code> <code class="literal">DEFAULT</code> <code class="literal">true</code> </span>] )
       → <code class="returnvalue">text[]</code>
      </p>
      <p>
       Divise <em class="parameter"><code>qualified_identifier</code></em> en un tableau
       d'identifiants, supprimant tout guillemet des identifiants
       individuels. Par défaut, les caractères supplémentaires après le
       dernier identifiant sont considérés comme une erreur ; si le
       second paramètre est <code class="literal">false</code>, alors ces caractères
       supplémentaires sont ignorés. (Ce comportement est utile pour analuser
       les noms d'objets comme des fonctions.) Il faut noter que cette
       fonction ne tronque pas les identifiants dont les noms sont trop
       longs. Si vous voulez cette troncature, vous pouvez convertir le
       résultat avec le type <code class="type">name[]</code>.
      </p>
      <p>
       <code class="literal">parse_ident('"SomeSchema".someTable')</code>
       → <code class="returnvalue">{SomeSchema,sometable}</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.13.1.1.1" class="indexterm"></a>
       <code class="function">pg_client_encoding</code> ( )
       → <code class="returnvalue">name</code>
      </p>
      <p>
       Renvoie le nom de l'encodage client actuel.
      </p>
      <p>
       <code class="literal">pg_client_encoding()</code>
       → <code class="returnvalue">UTF8</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.14.1.1.1" class="indexterm"></a>
       <code class="function">quote_ident</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie la chaîne donnée correctement placée entre guillemets comme un
       identifiant dans une requête <acronym class="acronym">SQL</acronym>. Les guillemets ne
       sont ajoutés que s'ils sont nécessaires (c'est-à-dire si la chaîne
       contient des caractères qui ne font pas partie de ceux autorisés
       habituellement pour les identifiants ou des caractères majuscules).
       Les guillemets dans le nom sont aussi doublés. Voir aussi <a class="xref" href="plpgsql-statements.html#PLPGSQL-QUOTE-LITERAL-EXAMPLE" title="Exemple 41.1. Mettre entre guillemets des valeurs dans des requêtes dynamiques">Exemple 41.1</a>.
      </p>
      <p>
       <code class="literal">quote_ident('Foo bar')</code>
       → <code class="returnvalue">"Foo bar"</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.15.1.1.1" class="indexterm"></a>
       <code class="function">quote_literal</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie la chaîne donnée correctement placée entre guillemets pour
       être utilisé comme une valeur littérale de type chaîne dans une requête
       <acronym class="acronym">SQL</acronym>. Les guillemets simples et antislashs présents
       dans la chaîne sont correctement doublés. Il faut noter que
       <code class="function">quote_literal</code> renvoie NULL en cas d'argument
       NULL. Si l'argument pourrait être NULL,
       <code class="function">quote_nullable</code> est généralement plus indiqué.
       Voir aussi <a class="xref" href="plpgsql-statements.html#PLPGSQL-QUOTE-LITERAL-EXAMPLE" title="Exemple 41.1. Mettre entre guillemets des valeurs dans des requêtes dynamiques">Exemple 41.1</a>.
      </p>
      <p>
       <code class="literal">quote_literal(E'O\'Reilly')</code>
       → <code class="returnvalue">'O''Reilly'</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">quote_literal</code> ( <code class="type">anyelement</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit la valeur donnée dans le type text et ajoute des guillemets
       comme pour une valeur. Les guillemets simples et antislashs présents
       dans la chaîne sont correctement doublés.
      </p>
      <p>
       <code class="literal">quote_literal(42.5)</code>
       → <code class="returnvalue">'42.5'</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.17.1.1.1" class="indexterm"></a>
       <code class="function">quote_nullable</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie la chaîne donnée convenablement placée entre guillemets pour
       être utilisée comme un littéral de type chaîne dans une requête
       <acronym class="acronym">SQL</acronym> ; ou, si l'argument vaut NULL, renvoie
       <code class="literal">NULL</code>. Les guillemets simples et antislashs présents
       dans la chaîne sont correctement doublés. Voir aussi <a class="xref" href="plpgsql-statements.html#PLPGSQL-QUOTE-LITERAL-EXAMPLE" title="Exemple 41.1. Mettre entre guillemets des valeurs dans des requêtes dynamiques">Exemple 41.1</a>.
      </p>
      <p>
       <code class="literal">quote_nullable(NULL)</code>
       → <code class="returnvalue">NULL</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">quote_nullable</code> ( <code class="type">anyelement</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit la valeur donnée dans le type text puis la place entre
       guillemets comme une valeur littérale ; ou, si l'argument vaut
       NULL, renvoie <code class="literal">NULL</code>. Les guillemets simples et
       antislashs présents dans la chaîne sont correctement doublés.
      </p>
      <p>
       <code class="literal">quote_nullable(42.5)</code>
       → <code class="returnvalue">'42.5'</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.19.1.1.1" class="indexterm"></a>
       <code class="function">regexp_count</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code>
       [<span class="optional">, <em class="parameter"><code>start</code></em> <code class="type">integer</code>
       [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] </span>] )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de fois où l'expression rationnelle POSIX
       <em class="parameter"><code>pattern</code></em> correspond à
       <em class="parameter"><code>string</code></em> ; voir
       <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_count('123456789012', '\d\d\d', 2)</code>
       → <code class="returnvalue">3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.20.1.1.1" class="indexterm"></a>
       <code class="function">regexp_instr</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code>
        [<span class="optional">, <em class="parameter"><code>start</code></em> <code class="type">integer</code>
        [<span class="optional">, <em class="parameter"><code>N</code></em> <code class="type">integer</code>
        [<span class="optional">, <em class="parameter"><code>endoption</code></em> <code class="type">integer</code>
        [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code>
        [<span class="optional">, <em class="parameter"><code>subexpr</code></em> <code class="type">integer</code> </span>] </span>] </span>] </span>] </span>] )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie la position dans <em class="parameter"><code>string</code></em> où la
       <em class="parameter"><code>N</code></em>-ième correspondance de l'expression
       rationnelle POSIX <em class="parameter"><code>pattern</code></em> survient, ou
       zéro s'il n'y a pas de correspondance ; voir
       <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_instr('ABCDEF', 'c(.)(..)', 1, 1, 0, 'i')</code>
       → <code class="returnvalue">3</code>
      </p>
      <p>
       <code class="literal">regexp_instr('ABCDEF', 'c(.)(..)', 1, 1, 0, 'i', 2)</code>
       → <code class="returnvalue">5</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.21.1.1.1" class="indexterm"></a>
       <code class="function">regexp_like</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code>
        [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Vérifie si une correspondance de l'expression rationnelle
       POSIX <em class="parameter"><code>pattern</code></em> survient dans
       <em class="parameter"><code>string</code></em> ; voir
       <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_like('Hello World', 'world$', 'i')</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.22.1.1.1" class="indexterm"></a>
       <code class="function">regexp_match</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">text[]</code>
      </p>
      <p>
       Renvoie les sous-chaînes dans la première correspondance de l'expression
       rationnelle POSIX <em class="parameter"><code>pattern</code></em> avec
       <em class="parameter"><code>string</code></em> ; voir <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_match('foobarbequebaz', '(bar)(beque)')</code>
       → <code class="returnvalue">{bar,beque}</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.23.1.1.1" class="indexterm"></a>
       <code class="function">regexp_matches</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">setof text[]</code>
      </p>
      <p>
       Renvoie les sous-chaînes dans la première correspondance de l'expression
       rationnelle POSIX <em class="parameter"><code>pattern</code></em> avec
       <em class="parameter"><code>string</code></em>, ou sous-chaînes parmi toutes les
       correspondances si l'option <code class="literal">g</code> est utilisée ; voir
       <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_matches('foobarbequebaz', 'ba.', 'g')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 {bar}
 {baz}
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.24.1.1.1" class="indexterm"></a>
       <code class="function">regexp_replace</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code>, <em class="parameter"><code>replacement</code></em> <code class="type">text</code>
        [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Remplace la sous-chaîne qui est la première correspondance de
       l'expression rationnelle POSIX <em class="parameter"><code>pattern</code></em>, ou toutes
       les correspondances si l'option <code class="literal">g</code> est utilisée ;
       voir <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_replace('Thomas', '.[mN]a.', 'M')</code>
       → <code class="returnvalue">ThM</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <code class="function">regexp_replace</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code>, <em class="parameter"><code>replacement</code></em> <code class="type">text</code>,
       <em class="parameter"><code>start</code></em> <code class="type">integer</code>
       [<span class="optional">, <em class="parameter"><code>N</code></em> <code class="type">integer</code>
       [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Remplace la sous-chaîne qui est la <em class="parameter"><code>N</code></em>-ième
      correspondance de l'expression rationnelle POSIX
      <em class="parameter"><code>pattern</code></em>, ou toutes les correspondances si
      <em class="parameter"><code>N</code></em> vaut zéro, avec la recherche commençant
      au <em class="parameter"><code>start</code></em>-ième caractère de
      <em class="parameter"><code>string</code></em>. Si <em class="parameter"><code>N</code></em> est omis,
      il vaut par défaut 1. Voir <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
     </p>
     <p>
      <code class="literal">regexp_replace('Thomas', '.', 'X', 3, 2)</code>
      → <code class="returnvalue">ThoXas</code>
     </p>
     <p>
      <code class="literal">regexp_replace(string=&gt;'hello world', pattern=&gt;'l', replacement=&gt;'XX', start=&gt;1, "N"=&gt;2)</code>
      → <code class="returnvalue">helXXo world</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.26.1.1.1" class="indexterm"></a>
       <code class="function">regexp_split_to_array</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">text[]</code>
      </p>
      <p>
       Divise <em class="parameter"><code>string</code></em> en utilisant une expression
       rationnelle POSIX comme délimiteur, produisant un tableau de
       résultats ; voir <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_split_to_array('hello world', '\s+')</code>
       → <code class="returnvalue">{hello,world}</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.27.1.1.1" class="indexterm"></a>
       <code class="function">regexp_split_to_table</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code> </span>] )
       → <code class="returnvalue">setof text</code>
      </p>
      <p>
       Divise <em class="parameter"><code>string</code></em> en utilisant une expression
       rationnelle POSIX comme délimiteur, produisant un tableau de
       résultats ; voir <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
      </p>
      <p>
       <code class="literal">regexp_split_to_table('hello world', '\s+')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 hello
 world
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.7.2.2.28.1.1.1" class="indexterm"></a>
      <code class="function">regexp_substr</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>pattern</code></em> <code class="type">text</code>
       [<span class="optional">, <em class="parameter"><code>start</code></em> <code class="type">integer</code>
       [<span class="optional">, <em class="parameter"><code>N</code></em> <code class="type">integer</code>
       [<span class="optional">, <em class="parameter"><code>flags</code></em> <code class="type">text</code>
       [<span class="optional">, <em class="parameter"><code>subexpr</code></em> <code class="type">integer</code> </span>] </span>] </span>] </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Renvoie la sous-chaîne de <em class="parameter"><code>string</code></em> qui correspond à
      la <em class="parameter"><code>N</code></em>-ième occurrence de l'expression rationnelle
      POSIX <em class="parameter"><code>pattern</code></em>, ou <code class="literal">NULL</code> s'il n'y
      a pas de correspondance ; voir <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>.
     </p>
     <p>
      <code class="literal">regexp_substr('ABCDEF', 'c(.)(..)', 1, 1, 'i')</code>
      → <code class="returnvalue">CDEF</code>
     </p>
     <p>
      <code class="literal">regexp_substr('ABCDEF', 'c(.)(..)', 1, 1, 'i', 2)</code>
      → <code class="returnvalue">EF</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.29.1.1.1" class="indexterm"></a>
       <code class="function">repeat</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>number</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Répète <em class="parameter"><code>string</code></em> le nombre de fois spécifié par
       <em class="parameter"><code>number</code></em>.
      </p>
      <p>
       <code class="literal">repeat('Pg', 4)</code>
       → <code class="returnvalue">PgPgPgPg</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.30.1.1.1" class="indexterm"></a>
       <code class="function">replace</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>from</code></em> <code class="type">text</code>,
       <em class="parameter"><code>to</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Remplace toutes les occurrences dans <em class="parameter"><code>string</code></em> de
       la sous-chaîne <em class="parameter"><code>from</code></em> avec la sous-chaîne
       <em class="parameter"><code>to</code></em>.
      </p>
      <p>
       <code class="literal">replace('abcdefabcdef', 'cd', 'XX')</code>
       → <code class="returnvalue">abXXefabXXef</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.31.1.1.1" class="indexterm"></a>
       <code class="function">reverse</code> ( <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Inverse l'ordre des caractères dans la chaîne.
      </p>
      <p>
       <code class="literal">reverse('abcde')</code>
       → <code class="returnvalue">edcba</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.32.1.1.1" class="indexterm"></a>
       <code class="function">right</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
       <code class="type"></code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie les <em class="parameter"><code>n</code></em> derniers caractères dans la
       chaîne, ou, si <em class="parameter"><code>n</code></em> est négatif, renvoie tous les
       caractères sauf les |<em class="parameter"><code>n</code></em>| premiers caractères.
      </p>
      <p>
       <code class="literal">right('abcde', 2)</code>
       → <code class="returnvalue">de</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.33.1.1.1" class="indexterm"></a>
       <code class="function">split_part</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>delimiter</code></em> <code class="type">text</code>,
       <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Divise <em class="parameter"><code>string</code></em> à chaque occurrence de
       <em class="parameter"><code>delimiter</code></em> et renvoie le
       <em class="parameter"><code>n</code></em>-ième champ (en comptant à partir de 1),
       ou quand <em class="parameter"><code>n</code></em> est négatif, renvoie le
       |<em class="parameter"><code>n</code></em>|-ième champ depuis la fin.
      </p>
      <p>
       <code class="literal">split_part('abc~@~def~@~ghi', '~@~', 2)</code>
       → <code class="returnvalue">def</code>
       </p>
       <p>
        <code class="literal">split_part('abc,def,ghi,jkl', ',', -2)</code>
        → <code class="returnvalue">ghi</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.34.1.1.1" class="indexterm"></a>
       <code class="function">starts_with</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>prefix</code></em> <code class="type">text</code> )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Renvoie true si <em class="parameter"><code>string</code></em> commence avec
       <em class="parameter"><code>prefix</code></em>.
      </p>
      <p>
       <code class="literal">starts_with('alphabet', 'alph')</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="FUNCTION-STRING-TO-ARRAY" class="indexterm"></a>
      <code class="function">string_to_array</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>delimiter</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>null_string</code></em> <code class="type">text</code> </span>] )
     → <code class="returnvalue">text[]</code>
    </p>
    <p>
     Divise <em class="parameter"><code>string</code></em> à chaque occurrence
     de <em class="parameter"><code>delimiter</code></em> et retourne les champs résultants
     dans un tableau de type <code class="type">text</code>.
     Si <em class="parameter"><code>delimiter</code></em> vaut <code class="literal">NULL</code>,
     chaque caractère dans <em class="parameter"><code>string</code></em> deviendra
     un élément à part du tableau final.
     Si <em class="parameter"><code>delimiter</code></em> est une chaîne vide, alors
     la chaîne <em class="parameter"><code>string</code></em> est traitée comme un champ entier.
     Si le paramètre <em class="parameter"><code>null_string</code></em> est renseigné et ne vaut
     pas <code class="literal">NULL</code>, les champs vérifiant ce paramètre seront
     remplacés par <code class="literal">NULL</code>. Voir aussi <a class="link" href="functions-array.html#FUNCTION-ARRAY-TO-STRING"><code class="function">array_to_string</code></a>.
    </p>
    <p>
     <code class="literal">string_to_array('xx~~yy~~zz', '~~', 'yy')</code>
     → <code class="returnvalue">{xx,NULL,zz}</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.10.7.2.2.36.1.1.1" class="indexterm"></a>
     <code class="function">string_to_table</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>delimiter</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>null_string</code></em> <code class="type">text</code> </span>] )
     → <code class="returnvalue">setof text</code>
    </p>
    <p>
     Divise <em class="parameter"><code>string</code></em> à chaque occurrence
     de <em class="parameter"><code>delimiter</code></em> et retourne les champs résultants
     dans un ensemble de lignes de type <code class="type">text</code>.
     Si <em class="parameter"><code>delimiter</code></em> vaut <code class="literal">NULL</code>,
     chaque caractère dans <em class="parameter"><code>string</code></em> deviendra
     une ligne séparée du résultat.
     Si <em class="parameter"><code>delimiter</code></em> est une chaîne vide, alors
     la chaîne <em class="parameter"><code>string</code></em> est traitée comme un champ entier.
     Si le paramètre <em class="parameter"><code>null_string</code></em> est renseigné et ne vaut
     pas <code class="literal">NULL</code>, les champs vérifiant ce paramètre seront
     remplacés par <code class="literal">NULL</code>.
    </p>
    <p>
     <code class="literal">string_to_table('xx~^~yy~^~zz', '~^~', 'yy')</code>
     → <code class="returnvalue"></code>
</p><pre class="programlisting">
 xx
 NULL
 zz
</pre><p>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.7.2.2.37.1.1.1" class="indexterm"></a>
      <code class="function">strpos</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>substring</code></em> <code class="type">text</code> )
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie la première position du <em class="parameter"><code>substring</code></em>
      indiqué à l'intérieur de <em class="parameter"><code>string</code></em>, ou zéro s'il
      n'est pas présent.
      (Identique à <code class="literal">position(<em class="parameter"><code>substring</code></em> in
      <em class="parameter"><code>string</code></em>)</code>, mais notez l'ordre inverse
      des arguments.)
     </p>
     <p>
      <code class="literal">strpos('high', 'ig')</code>
      → <code class="returnvalue">2</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.7.2.2.38.1.1.1" class="indexterm"></a>
      <code class="function">substr</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>, <em class="parameter"><code>start</code></em> <code class="type">integer</code> [<span class="optional">, <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Extrait la sous-chaîne de <em class="parameter"><code>string</code></em> commençant au
      <em class="parameter"><code>start</code></em>-ième caractère et s'étendant sur
      <em class="parameter"><code>count</code></em> caractères si ce dernier est spécifié.
      (Identique à <code class="literal">substring(<em class="parameter"><code>string</code></em>
      from <em class="parameter"><code>start</code></em>
      for <em class="parameter"><code>count</code></em>)</code>.)
     </p>
     <p>
      <code class="literal">substr('alphabet', 3)</code>
      → <code class="returnvalue">phabet</code>
     </p>
     <p>
      <code class="literal">substr('alphabet', 3, 2)</code>
      → <code class="returnvalue">ph</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.39.1.1.1" class="indexterm"></a>
       <code class="function">to_ascii</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p class="func_signature">
       <code class="function">to_ascii</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>encoding</code></em> <code class="type">name</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p class="func_signature">
       <code class="function">to_ascii</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>encoding</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit <em class="parameter"><code>string</code></em> en <acronym class="acronym">ASCII</acronym> à
       partir d'un autre encodage, qui peut être identifié par nom ou numéro.
       Si <em class="parameter"><code>encoding</code></em> est omis, l'encodage de la base est
       utilisé (ce qui, en réalité, est le seul cas utile). La conversion
       consiste principalement en la suppression des accents. La conversion
       est seulement supportée à partir des encodages
       <code class="literal">LATIN1</code>, <code class="literal">LATIN2</code>,
       <code class="literal">LATIN9</code> et <code class="literal">WIN1250</code>. (Voir le
       module <a class="xref" href="unaccent.html" title="F.48. unaccent -- un dictionnaire de recherche plein texte qui supprime les accents">unaccent</a> pour une autre solution, plus
       flexible.)
      </p>
      <p>
       <code class="literal">to_ascii('Karél')</code>
       → <code class="returnvalue">Karel</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.40.1.1.1" class="indexterm"></a>
       <code class="function">to_hex</code> ( <code class="type">integer</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p class="func_signature">
       <code class="function">to_hex</code> ( <code class="type">bigint</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit le nombre en sa représentation hexadécimale équivalente
       en complément à deux.
      </p>
      <p>
       <code class="literal">to_hex(2147483647)</code>
       → <code class="returnvalue">7fffffff</code>
       </p>
       <p>
        <code class="literal">to_hex(-1234)</code>
        → <code class="returnvalue">fffffb2e</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.10.7.2.2.41.1.1.1" class="indexterm"></a>
        <code class="function">to_oct</code> ( <code class="type">integer</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p class="func_signature">
        <code class="function">to_oct</code> ( <code class="type">bigint</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Convertit le nombre en sa représentation octale équivalente en complément à deux.
       </p>
       <p>
        <code class="literal">to_oct(2147483647)</code>
        → <code class="returnvalue">17777777777</code>
       </p>
       <p>
        <code class="literal">to_oct(-1234)</code>
        → <code class="returnvalue">37777775456</code>
      </p>
     </td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.10.7.2.2.42.1.1.1" class="indexterm"></a>
       <code class="function">translate</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>from</code></em> <code class="type">text</code>,
       <em class="parameter"><code>to</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Remplace chaque caractère de <em class="parameter"><code>string</code></em> qui
       correspond à un caractère dans l'ensemble <em class="parameter"><code>from</code></em>
       avec le caractère correspondant dans l'ensemble
       <em class="parameter"><code>to</code></em>. Si <em class="parameter"><code>from</code></em> est plus
       long que <em class="parameter"><code>to</code></em>, les occurrences des caractères
       supplémentaires dans <em class="parameter"><code>from</code></em> sont supprimées.
      </p>
      <p>
       <code class="literal">translate('12345', '143', 'ax')</code>
       → <code class="returnvalue">a2x5</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.10.7.2.2.43.1.1.1" class="indexterm"></a>
      <code class="function">unistr</code> ( <code class="type">text</code> )
      → <code class="returnvalue">text</code>
     </p>
     <p>
      Évalue les caractères Unicode échappés dans l'argument. Les caractères Unicode
      peuvent être spécifiés comme
      <code class="literal">\<em class="replaceable"><code>XXXX</code></em></code> (hexadécimal à 4
      chiffres), <code class="literal">\+<em class="replaceable"><code>XXXXXX</code></em></code>
      (hexadécimal à 6 chiffres),
      <code class="literal">\u<em class="replaceable"><code>XXXX</code></em></code> (hexadécimal à 4
      chiffres), ou <code class="literal">\U<em class="replaceable"><code>XXXXXXXX</code></em></code>
      (hexadécimal à 6 chiffres). Pour spécifier un antislash, écrire deux
      antislashs. Tous les autres caractères sont conservés littéralement.
     </p>

     <p>
      Si l'encodage du serveur n'est pas UTF-8, le code Unicode identifié
      par une de ces séquences échappées est converti dans l'encodage actuel
      du serveur ; une erreur est retournée quand la conversion n'est pas possible.
     </p>

     <p>
      Cette fonction founit une alternative (non standard) aux constantes de type chaîne
      avec des échappements en Unicode (voir <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS-UESCAPE" title="4.1.2.3. Constantes de chaînes avec des échappements Unicode">Section 4.1.2.3</a>).
     </p>

     <p>
      <code class="literal">unistr('d\0061t\+000061')</code>
      → <code class="returnvalue">data</code>
     </p>
     <p>
      <code class="literal">unistr('d\u0061t\U00000061')</code>
      → <code class="returnvalue">data</code>
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  Les fonctions <code class="function">concat</code>, <code class="function">concat_ws</code>
  et <code class="function">format</code> ont un nombre d'arguments variables, donc
  il est possible de passer les valeurs à concaténer ou à formater sous la
  forme d'un tableau marqué avec le mot-clé <code class="literal">VARIADIC</code>
  (voir <a class="xref" href="xfunc-sql.html#XFUNC-SQL-VARIADIC-FUNCTIONS" title="36.5.6. Fonctions SQL avec un nombre variables d'arguments">Section 36.5.6</a>). Les éléments du
  tableau sont traités comme s'ils étaient des arguments séparés dans la
  fonction. Si l'argument tableau est NULL, <code class="function">concat</code> et
  <code class="function">concat_ws</code> renvoient NULL, mais
  <code class="function">format</code> traite un NULL comme un tableau à zéro
  élément.
 </p><p>
  Voir aussi la fonction d'agrégat <code class="function">string_agg</code> in <a class="xref" href="functions-aggregate.html" title="9.21. Fonctions d'agrégat">Section 9.21</a>, et les fonctions de conversions entre des
  chaînes de caractères et le type <code class="type">bytea</code> dans <a class="xref" href="functions-binarystring.html#FUNCTIONS-BINARYSTRING-CONVERSIONS" title="Tableau 9.13. Fonctions de conversion texte/binaire">Tableau 9.13</a>.
 </p></div>

### 9\.4\.1\. <code class="function">format</code> { id="FUNCTIONS-STRING-FORMAT" }

<div class="pgContent"><a id="id-1.5.8.10.10.2" class="indexterm"></a><p>
   La fonction <code class="function">format</code> produit une sortie formatée
   suivant une chaîne de formatage, dans un style similaire à la fonction C
   <code class="function">sprintf</code>.
  </p><p>
   </p><pre class="synopsis">
<code class="function">format</code>(<em class="parameter"><code>formatstr</code></em> <code class="type">text</code> [<span class="optional">, <em class="parameter"><code>formatarg</code></em> <code class="type">"any"</code> [<span class="optional">, ...</span>] </span>])
   </pre><p>
   <em class="parameter"><code>formatstr</code></em> est une chaîne de formatage qui indique
   comment le résultat doit être formaté. Le texte de la chaîne de formatage
   est copié directement dans le résultat, à l'exception des
   <em class="firstterm">jokers de format</em>. Les jokers de format agissent
   comme des espaces réservés dans la chaîne définissant comment les
   arguments de la fonction doivent être formatés et insérés dans le
   résultat. Chaque argument <em class="parameter"><code>formatarg</code></em> est converti
   en texte suivant les règles d'affichage habituel pour son type de
   données, puis formaté et inséré dans la chaîne résultante suivant le
   joker de format.
  </p><p>
   Les jokers de format commencent par un caractère <code class="literal">%</code> et ont la forme
   suivante
   </p><pre class="synopsis">
%[<em class="parameter"><code>position</code></em>][<em class="parameter"><code>flags</code></em>][<em class="parameter"><code>width</code></em>]<em class="parameter"><code>type</code></em>
   </pre><p>
   où les champs composants sont :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>position</code></em> (optionnel)</span></dt><dd><p>
       Une chaîne de la forme <code class="literal"><em class="parameter"><code>n</code></em>$</code>
       où <em class="parameter"><code>n</code></em> est l'index de l'argument à afficher.
       L'index 1 correspond au premier argument après
       <em class="parameter"><code>formatstr</code></em>. Si <em class="parameter"><code>position</code></em>
       est omis, la valeur par défaut est d'utiliser le prochain argument en
       séquence.
      </p></dd><dt><span class="term"><em class="parameter"><code>flags</code></em> (optionnel)</span></dt><dd><p>
       Des options supplémentaires contrôlant comme la sortie du joker est
       formatée. Actuellement, le seul drapeau supporté est un signe moins
       (<code class="literal">-</code>) qui causera l'alignement à gauche de la valeur
       du champ. Ceci n'a d'effet que si <em class="parameter"><code>width</code></em> est
       précisé.
      </p></dd><dt><span class="term"><em class="parameter"><code>width</code></em> (optionnel)</span></dt><dd><p>
       Indique le nombre <span class="emphasis"><em>minimum</em></span> de caractères à
       utiliser pour afficher la sortie du joker. La sortie est remplie à
       gauche ou à droite (suivant la présence du drapeau
       <code class="literal">-</code>) avec autant d'espaces que nécessaire pour
       remplir la largeur indiquée. Une largeur trop petite ne cause pas la
       trincature de la sortie, mais est tout simplement ignorée. La largeur
       pourrait être indiquée en utilisant soit un entier positif, soit une
       astérisque (<code class="literal">*</code>) pour utiliser le prochain argument
       de la fonction soit une chaîne de la forme
       <code class="literal">*<em class="parameter"><code>n</code></em>$</code> pour utiliser le
       <em class="parameter"><code>n</code></em>-ième argument de la fonction comme
       information de largeur.
      </p><p>
       Si la largeur vient d'un argument de la fonction, cet argument est
       consommé avant l'argument utilisé pour la valeur du joker de format.
       Si l'argument de largeur est négatif, le résultat est un alignement à
       gauche (comme si le drapeau <code class="literal">-</code> avait été précisé) à
       l'intérieur du champ de longueur
       <code class="function">abs</code>(<em class="parameter"><code>width</code></em>).
      </p></dd><dt><span class="term"><em class="parameter"><code>type</code></em> (requis)</span></dt><dd><p>
       Le type de conversion de format à utiliser pour produire le résultat
       du joker de format. Les types suivants sont supportés :
       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">s</code> formate ma valeur en argument comme une
          simple chaîne. Une valeur NULL est traitée comme une chaîne vide.
         </p></li><li class="listitem"><p>
          <code class="literal">I</code> traite la valeur en argument comme un
          identifiant SQL, la plaçant entre guillemets doubles si
          nécessaire. Une valeur NULL est traitée comme une erreur
          (équivalent à <code class="function">quote_ident</code>).
         </p></li><li class="listitem"><p>
          <code class="literal">L</code> traite la valeur en argument comme un
          littérale SQL. Une valeur NULL est affichée comme la chaîne
          <code class="literal">NULL</code>, sans guillemets (équivalent à
          <code class="function">quote_nullable</code>).
         </p></li></ul></div><p>
      </p></dd></dl></div><p>
  </p><p>
   En plus des jokers de format décrits ci-dessus, la séquence spéciale
   <code class="literal">%%</code> est utilisable pour ajouter un caractère
   <code class="literal">%</code>.
  </p><p>
   Voici quelques exemples des conversions basiques de format :

   </p><pre class="screen">
SELECT format('Hello %s', 'World');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">Hello World</code>

SELECT format('Testing %s, %s, %s, %%', 'one', 'two', 'three');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">Testing one, two, three, %</code>

SELECT format('INSERT INTO %I VALUES(%L)', 'Foo bar', E'O\'Reilly');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">INSERT INTO "Foo bar" VALUES('O''Reilly')</code>

SELECT format('INSERT INTO %I VALUES(%L)', 'locations', 'C:\Program Files');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">INSERT INTO locations VALUES('C:\Program Files')</code>
   </pre><p>
  </p><p>
   Voici quelques exemples d'utilisation du champ
   <em class="parameter"><code>width</code></em> et du drapeau <code class="literal">-</code> :

   </p><pre class="screen">
SELECT format('|%10s|', 'foo');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|       foo|</code>

SELECT format('|%-10s|', 'foo');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|foo       |</code>

SELECT format('|%*s|', 10, 'foo');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|       foo|</code>

SELECT format('|%*s|', -10, 'foo');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|foo       |</code>

SELECT format('|%-*s|', 10, 'foo');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|foo       |</code>

SELECT format('|%-*s|', -10, 'foo');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|foo       |</code>
   </pre><p>
  </p><p>
   Ces exemples montrent l'utilisation du champ
   <em class="parameter"><code>position</code></em> :

   </p><pre class="screen">
SELECT format('Testing %3$s, %2$s, %1$s', 'one', 'two', 'three');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">Testing three, two, one</code>

SELECT format('|%*2$s|', 'foo', 10, 'bar');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|       bar|</code>

SELECT format('|%1$*2$s|', 'foo', 10, 'bar');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">|       foo|</code>
   </pre><p>
  </p><p>
   Contrairement à la fonction C standard <code class="function">sprintf</code>, la
   fonction <code class="function">format</code> de
   <span class="productname">PostgreSQL</span> autorise les jokers de format sans
   et avec des champs <em class="parameter"><code>position</code></em> mixés dans la même
   champs de formatage. Un joker de format sans champ
   <em class="parameter"><code>position</code></em> utilise toujours le prochain argument
   après le dernier argument consommé. De plus, la fonction
   <code class="function">format</code> ne requiert pas que tous les arguments de la
   fonction soient utilisés dans la chaîne de format. Par exemple :

   </p><pre class="screen">
SELECT format('Testing %3$s, %2$s, %s', 'one', 'two', 'three');
<em class="lineannotation"><span class="lineannotation">Résultat : </span></em><code class="computeroutput">Testing three, two, three</code>
   </pre><p>
  </p><p>
   Les jokers de format <code class="literal">%I</code> et <code class="literal">%L</code> sont
   particulièrement utiles pour construire en toute sécurité des requêtes
   SQL dynamiques. Voir <a class="xref" href="plpgsql-statements.html#PLPGSQL-QUOTE-LITERAL-EXAMPLE" title="Exemple 41.1. Mettre entre guillemets des valeurs dans des requêtes dynamiques">Exemple 41.1</a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-math.html" title="9.3. Fonctions et opérateurs mathématiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.3. Fonctions et opérateurs mathématiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-string.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-binarystring.html" title="9.5. Fonctions et opérateurs pour les chaînes binaires">9.5. Fonctions et opérateurs pour les chaînes binaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/functions-string.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-string.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
