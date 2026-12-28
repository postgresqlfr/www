---
title: "9.5. Fonctions et opérateurs pour les chaînes binaires"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs pour les chaînes binaires</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/functions-binarystring.html">17</a> / <a href="../16/functions-binarystring.html">16</a> / <a href="../15/functions-binarystring.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-string.html" title="9.4. Fonctions et opérateurs sur des chaînes de caractères"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.4. Fonctions et opérateurs sur des chaînes de caractères</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-binarystring.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-bitstring.html" title="9.6. Fonctions et opérateurs pour les chaînes de bit">9.6. Fonctions et opérateurs pour les chaînes de bit <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.5\. Fonctions et opérateurs pour les chaînes binaires { id="FUNCTIONS-BINARYSTRING" }

<div class="pgContent"><a id="id-1.5.8.11.2" class="indexterm"></a><p>
  Cette section décrit les fonctions et opérateurs pour examiner et
  manipuler des chaînes binaires, c'est-à-dire des valeurs de type
  <code class="type">bytea</code>. Beaucoup sont équivalentes, dans le but et dans la
  syntaxe, aux fonctions de chaînes de caractères décrites dans la section
  précédente.
 </p><p>
  Le standard <acronym class="acronym">SQL</acronym> définit certaines fonctions de chaînes
  de caractères utilisant des mots-clés plutôt que des virgules, pour
  séparer des arguments. Les détails sont dans <a class="xref" href="functions-binarystring.html#FUNCTIONS-BINARYSTRING-SQL" title="Tableau 9.11. Fonctions et opérateurs SQL pour des chaînes binaires">Tableau 9.11</a>.
  <span class="productname">PostgreSQL</span> fournit aussi des versions de ces
  fonctions utilisant la syntaxe d'appel de fonctions standards (voir <a class="xref" href="functions-binarystring.html#FUNCTIONS-BINARYSTRING-OTHER" title="Tableau 9.12. Autres fonctions de chaînes binaires">Tableau 9.12</a>).
 </p><div class="table" id="FUNCTIONS-BINARYSTRING-SQL"><p class="title"><strong>Tableau 9.11. Fonctions et opérateurs <acronym class="acronym">SQL</acronym> pour des chaînes binaires</strong></p><div class="table-contents"><table class="table" summary="Fonctions et opérateurs SQL pour des chaînes binaires" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction/Opérateur
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.1.1.1.1" class="indexterm"></a>
       <code class="type">bytea</code> <code class="literal">||</code> <code class="type">bytea</code>
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Concatène deux chaînes binaires.
      </p>
      <p>
       <code class="literal">'\x123456'::bytea || '\x789a00bcde'::bytea</code>
       → <code class="returnvalue">\x123456789a00bcde</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">bit_length</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de bits dans la chaîne binaire (8
       fois le résultat de <code class="function">octet_length</code>).
      </p>
      <p>
       <code class="literal">bit_length('\x123456'::bytea)</code>
       → <code class="returnvalue">24</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.11.5.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">btrim</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
      <em class="parameter"><code>bytesremoved</code></em> <code class="type">bytea</code> )
      → <code class="returnvalue">bytea</code>
     </p>
     <p>
      Supprime la chaîne la plus longue contenant seulement des octets
      apparaissant dans <em class="parameter"><code>bytesremoved</code></em> à partir du
      début et à la fin de <em class="parameter"><code>bytes</code></em>.
     </p>
     <p>
      <code class="literal">btrim('\x1234567890'::bytea, '\x9012'::bytea)</code>
      → <code class="returnvalue">\x345678</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.4.1.1.1" class="indexterm"></a>
       <code class="function">ltrim</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>bytesremoved</code></em> <code class="type">bytea</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Supprime la plus longue chaîne contenant seulement les octets apparaissant dans
       <em class="parameter"><code>bytesremoved</code></em> depuis le début de
       <em class="parameter"><code>bytes</code></em>.
      </p>
      <p>
       <code class="literal">ltrim('\x1234567890'::bytea, '\x9012'::bytea)</code>
       → <code class="returnvalue">\x34567890</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">octet_length</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'octets dans la chaîne binaire.
      </p>
      <p>
       <code class="literal">octet_length('\x123456'::bytea)</code>
       → <code class="returnvalue">3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.6.1.1.1" class="indexterm"></a>
       <code class="function">overlay</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code> <code class="literal">PLACING</code> <em class="parameter"><code>newsubstring</code></em> <code class="type">bytea</code> <code class="literal">FROM</code> <em class="parameter"><code>start</code></em> <code class="type">integer</code> [<span class="optional"> <code class="literal">FOR</code> <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Remplace la sous-chaîne de <em class="parameter"><code>bytes</code></em> commençant au
       <em class="parameter"><code>start</code></em>-ième octet et s'étendant sur
       <em class="parameter"><code>count</code></em> octets avec
       <em class="parameter"><code>newsubstring</code></em>. Si <em class="parameter"><code>count</code></em>
       est omis, sa valeur par défaut est la taille de
       <em class="parameter"><code>newsubstring</code></em>.
      </p>
      <p>
       <code class="literal">overlay('\x1234567890'::bytea placing '\002\003'::bytea from 2 for 3)</code>
       → <code class="returnvalue">\x12020390</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.7.1.1.1" class="indexterm"></a>
       <code class="function">position</code> ( <em class="parameter"><code>substring</code></em> <code class="type">bytea</code> <code class="literal">IN</code> <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie la première position de début de <em class="parameter"><code>substring</code></em>
       dans <em class="parameter"><code>bytes</code></em>, ou zéro s'il n'est pas présent.
      </p>
      <p>
       <code class="literal">position('\x5678'::bytea in '\x1234567890'::bytea)</code>
       → <code class="returnvalue">3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.11.5.2.2.8.1.1.1" class="indexterm"></a>
      <code class="function">rtrim</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
      <em class="parameter"><code>bytesremoved</code></em> <code class="type">bytea</code> )
      → <code class="returnvalue">bytea</code>
     </p>
     <p>
      Supprime la plus longue chaîne contenant seulement les octets apparaissant dans
      <em class="parameter"><code>bytesremoved</code></em> depuis la fin de
      <em class="parameter"><code>bytes</code></em>.
     </p>
     <p>
      <code class="literal">rtrim('\x1234567890'::bytea, '\x9012'::bytea)</code>
      → <code class="returnvalue">\x12345678</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.9.1.1.1" class="indexterm"></a>
       <code class="function">substring</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code> [<span class="optional"> <code class="literal">FROM</code> <em class="parameter"><code>start</code></em> <code class="type">integer</code> </span>] [<span class="optional"> <code class="literal">FOR</code> <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Extrait la sous-chaîne de <em class="parameter"><code>bytes</code></em> commençant au
       <em class="parameter"><code>start</code></em>-ième octet s'il est indiqué, et
       s'arrêtant après <em class="parameter"><code>count</code></em> octets s'il est indiqué.
       Il est nécessaire de fournir au moins soit
       <em class="parameter"><code>start</code></em> soit <em class="parameter"><code>count</code></em>.
      </p>
      <p>
       <code class="literal">substring('\x1234567890'::bytea from 3 for 2)</code>
       → <code class="returnvalue">\x5678</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.5.2.2.10.1.1.1" class="indexterm"></a>
       <code class="function">trim</code> ( [<span class="optional"> <code class="literal">LEADING</code> | <code class="literal">TRAILING</code> | <code class="literal">BOTH</code> </span>]
       <em class="parameter"><code>bytesremoved</code></em> <code class="type">bytea</code> <code class="literal">FROM</code>
       <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Supprime la plus longue chaîne contenant seulement les octets
       apparaissant dans <em class="parameter"><code>bytesremoved</code></em> à partir du
       début, de la fin ou des deux de <em class="parameter"><code>bytes</code></em>.
      </p>
      <p>
       <code class="literal">trim('\x9012'::bytea from '\x1234567890'::bytea)</code>
       → <code class="returnvalue">\x345678</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">trim</code> ( [<span class="optional"> <code class="literal">LEADING</code> | <code class="literal">TRAILING</code> | <code class="literal">BOTH</code> </span>] [<span class="optional"> <code class="literal">FROM</code> </span>]
       <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>bytesremoved</code></em> <code class="type">bytea</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Ceci est une syntaxe non standard pour <code class="function">trim()</code>.
      </p>
      <p>
       <code class="literal">trim(both from '\x1234567890'::bytea, '\x9012'::bytea)</code>
       → <code class="returnvalue">\x345678</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  Des fonctions supplémentaires de manipulation de chaîne binaire sont
  disponibles et listées dans <a class="xref" href="functions-binarystring.html#FUNCTIONS-BINARYSTRING-OTHER" title="Tableau 9.12. Autres fonctions de chaînes binaires">Tableau 9.12</a>. Certaines d'entre elles sont
  utilisées en interne pour implémenter les fonctions de chaînes du standard
  <acronym class="acronym">SQL</acronym> listées dans <a class="xref" href="functions-binarystring.html#FUNCTIONS-BINARYSTRING-SQL" title="Tableau 9.11. Fonctions et opérateurs SQL pour des chaînes binaires">Tableau 9.11</a>.
 </p><div class="table" id="FUNCTIONS-BINARYSTRING-OTHER"><p class="title"><strong>Tableau 9.12. Autres fonctions de chaînes binaires</strong></p><div class="table-contents"><table class="table" summary="Autres fonctions de chaînes binaires" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.11.7.2.2.1.1.1.1" class="indexterm"></a>
      <a id="id-1.5.8.11.7.2.2.1.1.1.2" class="indexterm"></a>
      <code class="function">bit_count</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Renvoie le nombre de bits initialisés dans une chaîne de bits (également appelée
      <span class="quote">« <span class="quote">popcount</span> »</span>).
     </p>
     <p>
      <code class="literal">bit_count('\x1234567890'::bytea)</code>
      → <code class="returnvalue">15</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.11.7.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">crc32</code> ( <code class="type">bytea</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule la valeur CRC-32 de la chaîne binaire.
     </p>
     <p>
      <code class="literal">crc32('abc'::bytea)</code>
      → <code class="returnvalue">891568578</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.11.7.2.2.3.1.1.1" class="indexterm"></a>
      <code class="function">crc32c</code> ( <code class="type">bytea</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Calcule la valeur CRC-32C de la chaîne binaire.
     </p>
     <p>
      <code class="literal">crc32c('abc'::bytea)</code>
      → <code class="returnvalue">910901175</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.4.1.1.1" class="indexterm"></a>
       <code class="function">get_bit</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>n</code></em> <code class="type">bigint</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Extrait le <a class="link" href="functions-binarystring.html#FUNCTIONS-ZEROBASED-NOTE">n</a>-ième bit
       de la chaîne binaire.
      </p>
      <p>
       <code class="literal">get_bit('\x1234567890'::bytea, 30)</code>
       → <code class="returnvalue">1</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">get_byte</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Extrait le <a class="link" href="functions-binarystring.html#FUNCTIONS-ZEROBASED-NOTE">n</a>-ième
       octet de la chaîne binaire.
      </p>
      <p>
       <code class="literal">get_byte('\x1234567890'::bytea, 4)</code>
       → <code class="returnvalue">144</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.6.1.1.1" class="indexterm"></a>
       <a id="id-1.5.8.11.7.2.2.6.1.1.2" class="indexterm"></a>
       <a id="id-1.5.8.11.7.2.2.6.1.1.3" class="indexterm"></a>
       <code class="function">length</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'octets de la chaîne binaire.
      </p>
      <p>
       <code class="literal">length('\x1234567890'::bytea)</code>
       → <code class="returnvalue">5</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">length</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>encoding</code></em> <code class="type">name</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de caractères de la chaîne binaire, en supposant
       qu'il s'agit de texte dans l'encodage indiqué par
       <em class="parameter"><code>encoding</code></em>.
      </p>
      <p>
       <code class="literal">length('jose'::bytea, 'UTF8')</code>
       → <code class="returnvalue">4</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.8.1.1.1" class="indexterm"></a>
       <code class="function">md5</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Calcule le <a class="link" href="functions-binarystring.html#FUNCTIONS-HASH-NOTE">hachage</a> MD5 dans
       la chaîne binaire, le résultat étant écrit en hexadécimal.
      </p>
      <p>
       <code class="literal">md5('Th\000omas'::bytea)</code>
       → <code class="returnvalue">8ab2d3c9689aaf18​b4958c334c82d8b1</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.11.7.2.2.9.1.1.1" class="indexterm"></a>
      <code class="function">reverse</code> ( <code class="type">bytea</code> )
      → <code class="returnvalue">bytea</code>
     </p>
     <p>
      Inverse l'ordre des octets dans la chaîne binaire.
     </p>
     <p>
      <code class="literal">reverse('\xabcd'::bytea)</code>
      → <code class="returnvalue">\xcdab</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.10.1.1.1" class="indexterm"></a>
       <code class="function">set_bit</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>n</code></em> <code class="type">bigint</code>,
       <em class="parameter"><code>newvalue</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Initialise le <a class="link" href="functions-binarystring.html#FUNCTIONS-ZEROBASED-NOTE">n</a>-ième
       bit dans la chaîne binaire à la valeur
       <em class="parameter"><code>newvalue</code></em>.
      </p>
      <p>
       <code class="literal">set_bit('\x1234567890'::bytea, 30, 0)</code>
       → <code class="returnvalue">\x1234563890</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.11.1.1.1" class="indexterm"></a>
       <code class="function">set_byte</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>n</code></em> <code class="type">integer</code>,
       <em class="parameter"><code>newvalue</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Initialise le <a class="link" href="functions-binarystring.html#FUNCTIONS-ZEROBASED-NOTE">n</a>-ième
       octet dans la chaîne binaire à la valeur
       <em class="parameter"><code>newvalue</code></em>.
      </p>
      <p>
       <code class="literal">set_byte('\x1234567890'::bytea, 4, 64)</code>
       → <code class="returnvalue">\x1234567840</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.12.1.1.1" class="indexterm"></a>
       <code class="function">sha224</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Calcule le <a class="link" href="functions-binarystring.html#FUNCTIONS-HASH-NOTE">hachage</a> SHA-224
       de la chaîne binaire.
      </p>
      <p>
       <code class="literal">sha224('abc'::bytea)</code>
       → <code class="returnvalue">\x23097d223405d8228642a477bda2​55b32aadbce4bda0b3f7e36c9da7</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.13.1.1.1" class="indexterm"></a>
       <code class="function">sha256</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Calcule le <a class="link" href="functions-binarystring.html#FUNCTIONS-HASH-NOTE">hachage</a> SHA-256
       de la chaîne binaire.
      </p>
      <p>
       <code class="literal">sha256('abc'::bytea)</code>
       → <code class="returnvalue">\xba7816bf8f01cfea414140de5dae2223​b00361a396177a9cb410ff61f20015ad</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.14.1.1.1" class="indexterm"></a>
       <code class="function">sha384</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Calcule le <a class="link" href="functions-binarystring.html#FUNCTIONS-HASH-NOTE">hachage</a> SHA-384
       de la chaîne binaire.
      </p>
      <p>
       <code class="literal">sha384('abc'::bytea)</code>
       → <code class="returnvalue">\xcb00753f45a35e8bb5a03d699ac65007​272c32ab0eded1631a8b605a43ff5bed​8086072ba1e7cc2358baeca134c825a7</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.15.1.1.1" class="indexterm"></a>
       <code class="function">sha512</code> ( <code class="type">bytea</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Calcule le <a class="link" href="functions-binarystring.html#FUNCTIONS-HASH-NOTE">hachage</a> SHA-512
       de la chaîne binaire.
      </p>
      <p>
       <code class="literal">sha512('abc'::bytea)</code>
       → <code class="returnvalue">\xddaf35a193617abacc417349ae204131​12e6fa4e89a97ea20a9eeee64b55d39a​2192992a274fc1a836ba3c23a3feebbd​454d4423643ce80e2a9ac94fa54ca49f</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.7.2.2.16.1.1.1" class="indexterm"></a>
       <code class="function">substr</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>, <em class="parameter"><code>start</code></em> <code class="type">integer</code> [<span class="optional">, <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Extrait la sous-chaîne de <em class="parameter"><code>bytes</code></em> commençant au
       <em class="parameter"><code>start</code></em>-ième octet, et s'étendant sur
       <em class="parameter"><code>count</code></em> octets si ce dernier est indiqué.
       (Identique à <code class="literal">substring(<em class="parameter"><code>bytes</code></em> from
        <em class="parameter"><code>start</code></em> for
        <em class="parameter"><code>count</code></em>)</code>.)
      </p>
      <p>
       <code class="literal">substr('\x1234567890'::bytea, 3, 2)</code>
       → <code class="returnvalue">\x5678</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p id="FUNCTIONS-ZEROBASED-NOTE">
  Les fonctions <code class="function">get_byte</code> et
  <code class="function">set_byte</code> numérotent le premier octet d'une chaîne
  binaire comme l'octet 0. Les fonctions <code class="function">get_bit</code> et
  <code class="function">set_bit</code> numérotent les bits à partir de la droite dans
  chaque octet. Par exemple, le bit 0 est le bit le moins significatif du
  premier octet, et le bit 15 est le bit le plus significatif du deuxième
  octet.
 </p><p id="FUNCTIONS-HASH-NOTE">
  Pour des raisons historiques, la fonction <code class="function">md5</code> renvoie
  une valeur encodée en hexadécimal de type <code class="type">text</code> alors que les
  fonctions SHA-2 renvoient le type <code class="type">bytea</code>. Utilisez les
  fonctions <a class="link" href="functions-binarystring.html#FUNCTION-ENCODE"><code class="function">encode</code></a> et <a class="link" href="functions-binarystring.html#FUNCTION-DECODE"><code class="function">decode</code></a> pour convertir
  entre les deux. Par exemple, écrivez <code class="literal">encode(sha256('abc'),
   'hex')</code> pour obtenir une représentation textuelle encodée en
  hexadécimal ou <code class="literal">decode(md5('abc'), 'hex')</code> pour obtenir
  une valeur de type <code class="type">bytea</code>.
 </p><p>
  <a id="id-1.5.8.11.10.1" class="indexterm"></a>
  <a id="id-1.5.8.11.10.2" class="indexterm"></a>
  Les fonctions de conversion de chaîne entre des ensembles de caractères
  différents (encodage), et pour représenter des données binaires arbitraires
  dans leur forme textuelle, sont affichées dans <a class="xref" href="functions-binarystring.html#FUNCTIONS-BINARYSTRING-CONVERSIONS" title="Tableau 9.13. Fonctions de conversion texte/binaire">Tableau 9.13</a>. Pour ces fonctions, un
  argument ou un résultat de type <code class="type">text</code> est exprimé dans
  l'encodage par défaut de la base de données alors que les arguments ou
  résultats de type <code class="type">bytea</code> sont dans un encodage nommé par un
  autre argument.
 </p><div class="table" id="FUNCTIONS-BINARYSTRING-CONVERSIONS"><p class="title"><strong>Tableau 9.13. Fonctions de conversion texte/binaire</strong></p><div class="table-contents"><table class="table" summary="Fonctions de conversion texte/binaire" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.11.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">convert</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>src_encoding</code></em> <code class="type">name</code>,
       <em class="parameter"><code>dest_encoding</code></em> <code class="type">name</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Convertit une chaîne binaire représentant du texte dans l'encodage
       <em class="parameter"><code>src_encoding</code></em> en une chaîne binaire dans
       l'encodage <em class="parameter"><code>dest_encoding</code></em> (voir <a class="xref" href="multibyte.html#MULTIBYTE-CONVERSIONS-SUPPORTED" title="23.3.4. Conversions disponibles entre jeux de caractères">Section 23.3.4</a> pour les conversions
       disponibles).
      </p>
      <p>
       <code class="literal">convert('text_in_utf8', 'UTF8', 'LATIN1')</code>
       → <code class="returnvalue">\x746578745f696e5f75746638</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.11.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">convert_from</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>src_encoding</code></em> <code class="type">name</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit une chaîne binaire représentant du texte dans l'encodage
       <em class="parameter"><code>src_encoding</code></em> vers le type <code class="type">text</code> dans
       l'encodage de la base de données (voir <a class="xref" href="multibyte.html#MULTIBYTE-CONVERSIONS-SUPPORTED" title="23.3.4. Conversions disponibles entre jeux de caractères">Section 23.3.4</a> pour les conversions
       disponibles).
      </p>
      <p>
       <code class="literal">convert_from('text_in_utf8', 'UTF8')</code>
       → <code class="returnvalue">text_in_utf8</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.11.11.2.2.3.1.1.1" class="indexterm"></a>
       <code class="function">convert_to</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>dest_encoding</code></em> <code class="type">name</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Convertit une chaîne de type <code class="type">text</code> (dans l'encodage de la
       base) en une chaîne binaire encodée dans l'encodage
       <em class="parameter"><code>dest_encoding</code></em> (voir <a class="xref" href="multibyte.html#MULTIBYTE-CONVERSIONS-SUPPORTED" title="23.3.4. Conversions disponibles entre jeux de caractères">Section 23.3.4</a> pour les conversions
       disponibles).
      </p>
      <p>
       <code class="literal">convert_to('some_text', 'UTF8')</code>
       → <code class="returnvalue">\x736f6d655f74657874</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="FUNCTION-ENCODE" class="indexterm"></a>
       <code class="function">encode</code> ( <em class="parameter"><code>bytes</code></em> <code class="type">bytea</code>,
       <em class="parameter"><code>format</code></em> <code class="type">text</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Encode les données binaires dans leur représentation textuelle ;
       les valeurs <em class="parameter"><code>format</code></em> disponibles sont :
       <a class="link" href="functions-binarystring.html#ENCODE-FORMAT-BASE64"><code class="literal">base64</code></a>,
       <a class="link" href="functions-binarystring.html#ENCODE-FORMAT-ESCAPE"><code class="literal">escape</code></a>,
       <a class="link" href="functions-binarystring.html#ENCODE-FORMAT-HEX"><code class="literal">hex</code></a>.
      </p>
      <p>
       <code class="literal">encode('123\000\001', 'base64')</code>
       → <code class="returnvalue">MTIzAAE=</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="FUNCTION-DECODE" class="indexterm"></a>
       <code class="function">decode</code> ( <em class="parameter"><code>string</code></em> <code class="type">text</code>,
       <em class="parameter"><code>format</code></em> <code class="type">text</code> )
       → <code class="returnvalue">bytea</code>
      </p>
      <p>
       Décode les données binaires à partir d'une représentation
       textuelle ; les valeurs supportées de
       <em class="parameter"><code>format</code></em> sont les mêmes que pour
       <code class="function">encode</code>.
      </p>
      <p>
       <code class="literal">decode('MTIzAAE=', 'base64')</code>
       → <code class="returnvalue">\x3132330001</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  Les fonctions <code class="function">encode</code> et <code class="function">decode</code>
  supportent les formats textuels suivants :

  </p><div class="variablelist"><dl class="variablelist"><dt id="ENCODE-FORMAT-BASE64"><span class="term">base64
     <a id="id-1.5.8.11.12.3.1.1.1" class="indexterm"></a></span> <a href="#ENCODE-FORMAT-BASE64" class="id_link">#</a></dt><dd><p>
      Le format <code class="literal">base64</code> est celui de la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc2045#section-6.8" target="_top">RFC 2045 Section
      6.8</a>. D'après la <acronym class="acronym">RFC</acronym>, les lignes encodées
      sont réparties sur 76
      caractères. Néanmoins, à la place du marqueur de fin de ligne CRLF
      MIME, seul un caractère nouvelle ligne est utilisée pour une fin de
      ligne. La fonction <code class="function">decode</code> ignore les caractères de
      retour chariot, de nouvelle ligne, l'espace et la tabulation. Sinon une
      erreur est levée  quand <code class="function">decode</code> se voit fourni des
      données base64 invalides  --  ceci incluant quand le remplissage en
      fin est incorrect.
     </p></dd><dt id="ENCODE-FORMAT-ESCAPE"><span class="term">escape
     <a id="id-1.5.8.11.12.3.2.1.1" class="indexterm"></a></span> <a href="#ENCODE-FORMAT-ESCAPE" class="id_link">#</a></dt><dd><p>
      Le format <code class="literal">escape</code> convertit les octets zéro et les
      octets avec le bit de poids fort configuré en séquences d'échappement
      octales (<code class="literal">\</code><em class="replaceable"><code>nnn</code></em>), et il
      double les antislashs. Les autres valeurs d'octet sont représentées
      littéralement. La fonction <code class="function">decode</code> lèvera une erreur
      si un antislash n'est pas suivi soit par un deuxième antislash ou par
      trois chiffres octals. Il accepte les autres valeurs sans changement.
     </p></dd><dt id="ENCODE-FORMAT-HEX"><span class="term">hex
     <a id="id-1.5.8.11.12.3.3.1.1" class="indexterm"></a></span> <a href="#ENCODE-FORMAT-HEX" class="id_link">#</a></dt><dd><p>
      Le format <code class="literal">hex</code> représente chacun 4 bits de données
      sous la forme d'un chiffre hexadécimal, de <code class="literal">0</code> à
      <code class="literal">f</code>, en écrivant le chiffre de haut niveau de chaque
      octet en premier. La fonction <code class="function">encode</code> affiche les
      chiffres hexadécimaux <code class="literal">a</code>-<code class="literal">f</code> en
      minuscule. Comme l'unité la plus petite des données est de 8 bits, un
      nombre pair de caractères est renvoyé par <code class="function">encode</code>.
      La fonction <code class="function">decode</code> accepte les caractères
      <code class="literal">a</code>-<code class="literal">f</code> en minuscule comme en
      majuscule. Une erreur est levée quand <code class="function">decode</code> se
      voit fourni des données hexadécimales invalides  --  ceci incluant
      un nombre impair de caractères.
     </p></dd></dl></div><p>
 </p><p>
  De plus, il est possible de convertir des valeurs intégrales vers et à
  partir du type <code class="type">bytea</code>. Convertir un entier en <code class="type">bytea</code>
  produit 2, 4 ou 8 octets, suivant la largeur du type entier. Le résultat
  est la représention de l'entier avec l'octet le plus signifiant en premier.
  Quelques exemples :
</p><pre class="programlisting">
134::smallint::bytea          <em class="lineannotation"><span class="lineannotation">\x04d2</span></em>
cst(1234 as bytea)            <em class="lineannotation"><span class="lineannotation">\x000004d2</span></em>
cst(-1234 as bytea)           <em class="lineannotation"><span class="lineannotation">\xfffffb2e</span></em>
'x8000'::bytea::smallint      <em class="lineannotation"><span class="lineannotation">-32768</span></em>
'x8000'::bytea::integer       <em class="lineannotation"><span class="lineannotation">32768</span></em>
</pre><p>
  Convertir un <code class="type">bytea</code> en un entier lèvera une erreur si la longueur
  du <code class="type">bytea</code> dépasse la largeur du type entier.
 </p><p>
  Voir aussi la fonction d'agrégat <code class="function">string_agg</code> dans <a class="xref" href="functions-aggregate.html" title="9.21. Fonctions d'agrégat">Section 9.21</a> et les fonctions sur les Large Objects dans
  <a class="xref" href="lo-funcs.html" title="33.4. Fonctions du côté serveur">Section 33.4</a>.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-string.html" title="9.4. Fonctions et opérateurs sur des chaînes de caractères"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.4. Fonctions et opérateurs sur des chaînes de caractères</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/functions-binarystring.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-bitstring.html" title="9.6. Fonctions et opérateurs pour les chaînes de bit">9.6. Fonctions et opérateurs pour les chaînes de bit <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/functions-binarystring.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-binarystring.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
