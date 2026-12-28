---
title: "9.6. Fonctions et opérateurs pour les chaînes de bit"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs pour les chaînes de bit</span><div class="supported-versions">Supported Versions: <a href="../18/functions-bitstring.html">18</a> / <a href="../17/functions-bitstring.html">17</a> / <a href="../16/functions-bitstring.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-binarystring.html" title="9.5. Fonctions et opérateurs pour les chaînes binaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.5. Fonctions et opérateurs pour les chaînes binaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-bitstring.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-matching.html" title="9.7. Correspondance de motif">9.7. Correspondance de motif <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.6\. Fonctions et opérateurs pour les chaînes de bit { id="FUNCTIONS-BITSTRING" }

<div class="pgContent"><a id="id-1.5.8.12.2" class="indexterm"></a><p>
  Cette section décrit les fonctions et opérateurs pour examiner et
  manipuler les chaînes de bit, c'est-à-dire des valeurs de type
  <code class="type">bit</code> et <code class="type">bit varying</code>. (Alors que seul le type
  <code class="type">bit</code> est mentionné dans ces tables, les valeurs de type
  <code class="type">bit varying</code> peuvent être utilisées de façon interchangeable.)
  Les chaînes de bit supportent les opérateurs de comparaison habituels
  indiqués dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a>, ainsi que
  les opérateurs montrés dans <a class="xref" href="functions-bitstring.html#FUNCTIONS-BIT-STRING-OP-TABLE" title="Tableau 9.14. Opérateurs pour les chaînes de bit">Tableau 9.14</a>.
 </p><div class="table" id="FUNCTIONS-BIT-STRING-OP-TABLE"><p class="title"><strong>Tableau 9.14. Opérateurs pour les chaînes de bit</strong></p><div class="table-contents"><table class="table" summary="Opérateurs pour les chaînes de bit" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Opérateur
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">bit</code> <code class="literal">||</code> <code class="type">bit</code>
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       Concaténation
      </p>
      <p>
       <code class="literal">B'10001' || B'011'</code>
       → <code class="returnvalue">10001011</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">bit</code> <code class="literal">&amp;</code> <code class="type">bit</code>
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       AND bit à bit (les arguments doivent être de même longueur)
      </p>
      <p>
       <code class="literal">B'10001' &amp; B'01101'</code>
       → <code class="returnvalue">00001</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">bit</code> <code class="literal">|</code> <code class="type">bit</code>
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       OR bit à bit (les arguments doivent être de même longueur)
      </p>
      <p>
       <code class="literal">B'10001' | B'01101'</code>
       → <code class="returnvalue">11101</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">bit</code> <code class="literal">#</code> <code class="type">bit</code>
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       OR exclusif bit à bit (les arguments doivent être de même longueur)
      </p>
      <p>
       <code class="literal">B'10001' # B'01101'</code>
       → <code class="returnvalue">11100</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="literal">~</code> <code class="type">bit</code>
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       NOT bit à bit
      </p>
      <p>
       <code class="literal">~ B'10001'</code>
       → <code class="returnvalue">01110</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">bit</code> <code class="literal">&lt;&lt;</code> <code class="type">integer</code>
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       Décalage à gauche bit à bit
       (la longueur de la chaîne est préservée)
      </p>
      <p>
       <code class="literal">B'10001' &lt;&lt; 3</code>
       → <code class="returnvalue">01000</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">bit</code> <code class="literal">&gt;&gt;</code> <code class="type">integer</code>
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       Décalage à droite bit à bit
       (la longueur de la chaîne est préservée)
      </p>
      <p>
       <code class="literal">B'10001' &gt;&gt; 2</code>
       → <code class="returnvalue">00100</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  Certaines des fonctions disponibles pour les chaînes binaires sont aussi
  disponibles pour les chaînes de bit, comme indiquées dans <a class="xref" href="functions-bitstring.html#FUNCTIONS-BIT-STRING-TABLE" title="Tableau 9.15. Fonctions pour les chaînes de bit">Tableau 9.15</a>.
 </p><div class="table" id="FUNCTIONS-BIT-STRING-TABLE"><p class="title"><strong>Tableau 9.15. Fonctions pour les chaînes de bit</strong></p><div class="table-contents"><table class="table" summary="Fonctions pour les chaînes de bit" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.12.6.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">bit_count</code> ( <code class="type">bit</code> )
      → <code class="returnvalue">bigint</code>
     </p>
     <p>
      Retourne le nombre de bits initialisés dans la chaîne de bits (aussi appelée
      <span class="quote">« <span class="quote">popcount</span> »</span>).
     </p>
     <p>
      <code class="literal">bit_count(B'10111')</code>
      → <code class="returnvalue">4</code>
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">bit_length</code> ( <code class="type">bit</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de bits d'une chaîne de bit.
      </p>
      <p>
       <code class="literal">bit_length(B'10111')</code>
       → <code class="returnvalue">5</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.3.1.1.1" class="indexterm"></a>
       <a id="id-1.5.8.12.6.2.2.3.1.1.2" class="indexterm"></a>
       <code class="function">length</code> ( <code class="type">bit</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre de bits d'une chaîne de bit.
      </p>
      <p>
       <code class="literal">length(B'10111')</code>
       → <code class="returnvalue">5</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.4.1.1.1" class="indexterm"></a>
       <code class="function">octet_length</code> ( <code class="type">bit</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'octets d'une chaîne de bit.
      </p>
      <p>
       <code class="literal">octet_length(B'1011111011')</code>
       → <code class="returnvalue">2</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">overlay</code> ( <em class="parameter"><code>bits</code></em> <code class="type">bit</code> <code class="literal">PLACING</code> <em class="parameter"><code>newsubstring</code></em> <code class="type">bit</code> <code class="literal">FROM</code> <em class="parameter"><code>start</code></em> <code class="type">integer</code> [<span class="optional"> <code class="literal">FOR</code> <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       Remplace la sous-chaîne de <em class="parameter"><code>bits</code></em> commençant au
       <em class="parameter"><code>start</code></em>-ième bit et s'étendant sur
       <em class="parameter"><code>count</code></em> bits avec
       <em class="parameter"><code>newsubstring</code></em>. Si <em class="parameter"><code>count</code></em>
       est omis, sa valeur par défaut est la longueur de
       <em class="parameter"><code>newsubstring</code></em>.
      </p>
      <p>
       <code class="literal">overlay(B'01010101010101010' placing B'11111' from 2 for 3)</code>
       → <code class="returnvalue">0111110101010101010</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.6.1.1.1" class="indexterm"></a>
       <code class="function">position</code> ( <em class="parameter"><code>substring</code></em> <code class="type">bit</code> <code class="literal">IN</code> <em class="parameter"><code>bits</code></em> <code class="type">bit</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie la position de départ de <em class="parameter"><code>substring</code></em>
       dans <em class="parameter"><code>bits</code></em>, ou zéro s'il n'est pas présent.
      </p>
      <p>
       <code class="literal">position(B'010' in B'000001101011')</code>
       → <code class="returnvalue">8</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.7.1.1.1" class="indexterm"></a>
       <code class="function">substring</code> ( <em class="parameter"><code>bits</code></em> <code class="type">bit</code> [<span class="optional"> <code class="literal">FROM</code> <em class="parameter"><code>start</code></em> <code class="type">integer</code> </span>] [<span class="optional"> <code class="literal">FOR</code> <em class="parameter"><code>count</code></em> <code class="type">integer</code> </span>] )
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       Extrait la sous-chaîne de <em class="parameter"><code>bits</code></em> commençant au
       <em class="parameter"><code>start</code></em>-ième bit s'il est précisé, et s'arrêtant
       après <em class="parameter"><code>count</code></em> bits s'il est précisé. Il est
       requis qu'au moins soit <em class="parameter"><code>start</code></em> soit
       <em class="parameter"><code>count</code></em> soient renseignés.
      </p>
      <p>
       <code class="literal">substring(B'110010111111' from 3 for 2)</code>
       → <code class="returnvalue">00</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.8.1.1.1" class="indexterm"></a>
       <code class="function">get_bit</code> ( <em class="parameter"><code>bits</code></em> <code class="type">bit</code>,
       <em class="parameter"><code>n</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Extrait le <em class="parameter"><code>n</code></em>-ième bit de la chaîne de bits.
       Le premier bit (le plus à gauche) est le bit 0.
      </p>
      <p>
       <code class="literal">get_bit(B'101010101010101010', 6)</code>
       → <code class="returnvalue">1</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.12.6.2.2.9.1.1.1" class="indexterm"></a>
       <code class="function">set_bit</code> ( <em class="parameter"><code>bits</code></em> <code class="type">bit</code>,
       <em class="parameter"><code>n</code></em> <code class="type">integer</code>,
       <em class="parameter"><code>newvalue</code></em> <code class="type">integer</code> )
       → <code class="returnvalue">bit</code>
      </p>
      <p>
       Initialise le <em class="parameter"><code>n</code></em>-ième bit dans la chaîne de bit
       avec <em class="parameter"><code>newvalue</code></em>. Le premier bit (le plus à
       gauche) est le bit 0.
      </p>
      <p>
       <code class="literal">set_bit(B'101010101010101010', 6, 0)</code>
       → <code class="returnvalue">101010001010101010</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  De plus, il est possible de convertir les valeurs intégrales à partir ou
  vers le type <code class="type">bit</code>. Convertir un entier en <code class="type">bit(n)</code>
  copie les <code class="literal">n</code> bits les plus à droite. Convertir un entier
  en une chaîne de bits, dont la largeur est plus importante que l'entier
  lui-même, l'étendra sur la gauche. Quelques exemples :
  </p><pre class="programlisting">
44::bit(10)                    <em class="lineannotation"><span class="lineannotation">0000101100</span></em>
44::bit(3)                     <em class="lineannotation"><span class="lineannotation">100</span></em>
cast(-44 as bit(12))           <em class="lineannotation"><span class="lineannotation">111111010100</span></em>
'1110'::bit(4)::integer        <em class="lineannotation"><span class="lineannotation">14</span></em>
  </pre><p>
  Il faut noter que la conversion vers simplement <span class="quote">« <span class="quote">bit</span> »</span>
  signifie une conversion vers <code class="literal">bit(1)</code>, et ne renverra
  donc que le bit le moins significatif de l'entier.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-binarystring.html" title="9.5. Fonctions et opérateurs pour les chaînes binaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.5. Fonctions et opérateurs pour les chaînes binaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/functions-bitstring.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-matching.html" title="9.7. Correspondance de motif">9.7. Correspondance de motif <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/functions-bitstring.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-bitstring.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
