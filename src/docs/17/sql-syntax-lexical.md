---
title: "4.1. Structure lexicale"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="sql-syntax.html">Syntaxe SQL</a></span> » <span class="breadcrumb-node">Structure lexicale</span><div class="supported-versions">Supported Versions: <a href="../18/sql-syntax-lexical.html">18</a> / <strong>17</strong> / <a href="../16/sql-syntax-lexical.html">16</a> / <a href="../15/sql-syntax-lexical.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-syntax.html" title="Chapitre 4. Syntaxe SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 4. Syntaxe SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-syntax.html" title="Chapitre 4. Syntaxe SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-syntax-lexical.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-expressions.html" title="4.2. Expressions de valeurs">4.2. Expressions de valeurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 4\.1\. Structure lexicale { id="SQL-SYNTAX-LEXICAL" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS">4.1.1. identificateurs et mots-clés</a></span></dt><dt><span class="sect2"><a href="sql-syntax-lexical.html#SQL-SYNTAX-CONSTANTS">4.1.2. Constantes</a></span></dt><dt><span class="sect2"><a href="sql-syntax-lexical.html#SQL-SYNTAX-OPERATORS">4.1.3. Opérateurs</a></span></dt><dt><span class="sect2"><a href="sql-syntax-lexical.html#SQL-SYNTAX-SPECIAL-CHARS">4.1.4. Caractères spéciaux</a></span></dt><dt><span class="sect2"><a href="sql-syntax-lexical.html#SQL-SYNTAX-COMMENTS">4.1.5. Commentaires</a></span></dt><dt><span class="sect2"><a href="sql-syntax-lexical.html#SQL-PRECEDENCE">4.1.6. Précédence d'opérateurs</a></span></dt></dl></div><a id="id-1.5.3.5.2" class="indexterm"></a><p>
   Une entrée SQL consiste en une séquence de <em class="firstterm">commandes</em>.
   Une commande est composée d'une séquence de <em class="firstterm">jetons</em>,
   terminés par un point-virgule (<span class="quote">« <span class="quote">;</span> »</span>). La fin du flux en entrée
   termine aussi une commande. Les jetons valides dépendent de la syntaxe
   particulière de la commande.
  </p><p>
   Un jeton peut être un <em class="firstterm">mot-clé</em>, un
   <em class="firstterm">identificateur</em>, un <em class="firstterm">identificateur entre
    guillemets</em>, une <em class="firstterm">constante</em> ou un symbole
   de caractère spécial. Les jetons sont normalement séparés par des espaces
   blancs (espace, tabulation, nouvelle ligne), mais n'ont pas besoin de l'être
   s'il n'y a pas d'ambiguïté (ce qui est seulement le cas si un caractère
   spécial est adjacent à des jetons d'autres types).
  </p><p>
   Par exemple, ce qui suit est (syntaxiquement) valide pour une entrée
   SQL :
   </p></div>

```sql
SELECT * FROM MA_TABLE;
UPDATE MA_TABLE SET A = 5;
INSERT INTO MA_TABLE VALUES (3, 'salut ici');
```

<div class="pgContent"><p>
    C'est une séquence de trois commandes, une par ligne (bien que cela ne soit
    pas requis , plusieurs commandes peuvent se trouver sur une même ligne
    et une commande peut se répartir sur plusieurs lignes).
   </p><p>
   De plus, des <em class="firstterm">commentaires</em> peuvent se trouver dans
   l'entrée SQL. Ce ne sont pas des jetons, ils sont réellement équivalents à
   un espace blanc.
  </p><p>
   La syntaxe SQL n'est pas très cohérente en ce qui concerne les jetons
   identificateurs des commandes, lesquels sont des opérandes ou des
   paramètres. Les premiers jetons sont généralement le nom de la commande.
   Dans l'exemple ci-dessus, nous parlons d'une commande <span class="quote">« <span class="quote">SELECT</span> »</span>,
   d'une commande <span class="quote">« <span class="quote">UPDATE</span> »</span> et d'une commande <span class="quote">« <span class="quote">INSERT</span> »</span>.
   Mais en fait, la commande <code class="command">UPDATE</code> requiert toujours un
   jeton <code class="token">SET</code> apparaissant à une certaine position, et cette
   variante particulière d'<code class="command">INSERT</code> requiert aussi un
   <code class="token">VALUES</code> pour être complète. Les règles précises de syntaxe
   pour chaque commande sont décrites dans la <a class="xref" href="reference.html" title="Partie VI. Référence">Partie VI</a>.
  </p></div>

### 4\.1\.1\. identificateurs et mots\-clés { id="SQL-SYNTAX-IDENTIFIERS" }

<div class="pgContent"><a id="id-1.5.3.5.8.2" class="indexterm"></a><a id="id-1.5.3.5.8.3" class="indexterm"></a><a id="id-1.5.3.5.8.4" class="indexterm"></a><p>
    Les jetons tels que <code class="token">SELECT</code>, <code class="token">UPDATE</code> ou
    <code class="token">VALUES</code> dans l'exemple ci-dessus sont des exemples de
    <em class="firstterm">mots-clés</em>, c'est-à-dire des mots qui ont une
    signification dans le langage SQL. Les jetons <code class="token">MA_TABLE</code> et
    <code class="token">A</code> sont des exemples d'<em class="firstterm">identificateurs</em>.
    Ils identifient des noms de tables, colonnes ou d'autres objets de la base
    de données, suivant la commande qui a été utilisée. Du coup, ils sont
    quelques fois simplement nommées des <span class="quote">« <span class="quote">noms</span> »</span>. Les mots-clés et
    les identificateurs ont la même structure lexicale, signifiant que quelqu'un
    ne peut pas savoir si un jeton est un identificateur ou un mot-clé sans
    connaître le langage. Une liste complète des mots-clés est disponible dans
    l'<a class="xref" href="sql-keywords-appendix.html" title="Annexe C. Mots-clés SQL">Annexe C</a>.
   </p><p>
    Les identificateurs et les mots-clés SQL doivent commencer avec une lettre
    (<code class="literal">a</code>-<code class="literal">z</code>, mais aussi des lettres de
    marques diacritiques différentes et des lettres non latines) ou un tiret bas
    (<code class="literal">_</code>). Les caractères suivants dans un identificateur ou
    dans un mot-clé peuvent être des lettres, des tirets bas, des chiffres
    (<code class="literal">0</code>-<code class="literal">9</code>) ou des signes dollar
    (<code class="literal">$</code>). Notez que les signes dollar ne sont pas autorisés
    en tant qu'identificateur d'après le standard SQL, donc leur utilisation
    pourrait rendre les applications moins portables. Le standard SQL ne
    définira pas un mot-clé contenant des chiffres ou commençant ou finissant
    par un tiret bas, donc les identificateurs de cette forme sont sûrs de ne
    pas entrer en conflit avec les futures extensions du standard.
   </p><p>
   <a id="id-1.5.3.5.8.7.1" class="indexterm"></a>
    Le système utilise au plus <code class="symbol">NAMEDATALEN</code>-1 octets d'un
    identificateur ; les noms longs peuvent être écrits dans des commandes,
    mais ils seront tronqués. Par défaut, <code class="symbol">NAMEDATALEN</code> vaut 64.
    Du coup, la taille maximale de l'identificateur est de 63 octets. Si cette
    limite est problématique, elle peut être élevée en modifiant
    <code class="symbol">NAMEDATALEN</code> dans
    <code class="filename">src/include/pg_config_manual.h</code>.
   </p><p>
    <a id="id-1.5.3.5.8.8.1" class="indexterm"></a>
    Les mots-clés et les identificateurs sans guillemets doubles sont
    insensibles à la casse. Du coup :
</p></div>

```sql
UPDATE MA_TABLE SET A = 5;
```

<div class="pgContent"><p>
    peut aussi s'écrire de cette façon :
</p></div>

```sql
uPDaTE ma_TabLE SeT a = 5;
```

<div class="pgContent"><p>
    Une convention couramment utilisée revient à écrire les mots-clés en
    majuscule et les noms en minuscule, c'est-à-dire :
</p></div>

```sql
UPDATE ma_table SET a = 5;
```

<div class="pgContent"><p>
   </p><p>
    <a id="id-1.5.3.5.8.9.1" class="indexterm"></a>
    Voici un deuxième type d'identificateur : l'<em class="firstterm">identificateur
    délimité</em> ou l'<em class="firstterm">identificateur entre
    guillemets</em>. Il est formé en englobant une séquence arbitraire de
    caractères entre des guillemets doubles (<code class="literal">"</code>). Un
    identificateur délimité est toujours un identificateur, jamais un mot-clé.
    Donc, <code class="literal">"select"</code> pourrait être utilisé pour faire référence
    à une colonne ou à une table nommée <span class="quote">« <span class="quote">select</span> »</span>, alors qu'un
    <code class="literal">select</code> sans guillemets sera pris pour un mot-clé et, du
    coup, pourrait provoquer une erreur d'analyse lorsqu'il est utilisé alors
    qu'un nom de table ou de colonne est attendu. L'exemple peut être écrit avec
    des identificateurs entre guillemets comme ceci :
</p></div>

```sql
UPDATE "ma_table" SET "a" = 5;
```

<div class="pgContent"><p>
   </p><p>
    Les identificateurs entre guillemets peuvent contenir tout caractère autre
    que celui de code 0. (Pour inclure un guillemet double, écrivez deux
    guillemets doubles.) Ceci permet la construction de noms de tables et de
    colonnes qui ne seraient pas possibles autrement, comme des noms contenant
    des espaces ou des arobases. La limitation de la longueur s'applique
    toujours.
   </p><p>
    Mettre entre guillemets un identifiant le rend sensible à la casse, alors
    que les noms sans guillemets sont toujours transformés en minuscule. Par
    exemple, les identifiants <code class="literal">FOO</code>, <code class="literal">foo</code>
    et <code class="literal">"foo"</code> sont considérés identiques par
    <span class="productname">PostgreSQL</span>, mais <code class="literal">"Foo"</code> et
    <code class="literal">"FOO"</code> sont différents des trois premiers et entre eux.
    (la mise en minuscule des noms sans guillemets dans
    <span class="productname">PostgreSQL</span> est incompatible avec le standard
    SQL, qui indique que les noms sans guillemets devraient être convertis en
    majuscule. De ce fait, <code class="literal">foo</code> devrait être équivalent à
    <code class="literal">"FOO"</code>, et non pas à <code class="literal">"foo"</code>, d'après
    le standard. Si vous voulez écrire des applications portables, il est
    conseillé de soit toujours mettre les noms entre guillemets, soit ne
    jamais les mettre entre guillemets.)
   </p><a id="id-1.5.3.5.8.12" class="indexterm"></a><p>
    Une variante des identificateurs entre guillemets permet d'inclure des
    caractères Unicode échappés en les identifiant par leur point de code.
    Cette variante commence par <code class="literal">U&amp;</code> (U en majuscule ou
    minuscule suivi par un « et commercial ») immédiatement suivis par un
    guillemet double d'ouverture, sans espace entre eux. Par exemple
    <code class="literal">U&amp;"foo"</code>. (Notez que c'est source d'ambiguïté avec
    l'opérateur <code class="literal">&amp;</code>. Utilisez les espaces autour de
    l'opérateur pour éviter ce problème.) À l'intérieur des guillemets, les
    caractères Unicode peuvent être indiqués dans une forme échappée en écrivant
    un antislash suivi par le code hexadécimal sur quatre chiffres ou, autre
    possibilité, un antislash suivi du signe plus suivi d'un code hexadécimal
    sur six chiffres. Par exemple, l'identificateur <code class="literal">"data"</code>
    peut être écrit ainsi :
</p><pre class="programlisting">
U&amp;"d\0061t\+000061"
   </pre><p>
   L'exemple suivant, moins trivial, écrit le mot russe <span class="quote">« <span class="quote">slon</span> »</span>
   (éléphant) en lettres cyrilliques :
   </p><pre class="programlisting">
U&amp;"\0441\043B\043E\043D"
   </pre><p>
  </p><p>
   Si un caractère d'échappement autre que l'antislash est désiré, il peut
   être indiqué en utilisant la clause <code class="literal">UESCAPE</code>
   <a id="id-1.5.3.5.8.14.2" class="indexterm"></a> après la chaîne. Par
   exemple :
   </p><pre class="programlisting">
U&amp;"d!0061t!+000061" UESCAPE '!'
   </pre><p>
   La chaîne d'échappement peut être tout caractère simple autre qu'un chiffre
   hexadécimal, le signe plus, un guillemet simple ou double, ou un espace
   blanc. Notez que le caractère d'échappement est écrit entre guillemets
   simples, pas entre guillemets doubles,
   après <code class="literal">UESCAPE</code>.
  </p><p>
   Pour inclure le caractère d'échappement dans l'identificateur sans
   interprétation, écrivez-le deux fois.
  </p><p>
   La forme sur quatre chiffres et la forme sur six chiffres peuvent être
   utilisées pour indiquer des paires UTF-16, composant ainsi des caractères
   comprenant des points de code plus grands que U+FFFF (et ce, bien que la
   disponibilité de la forme sur six chiffres ne le nécessite pas
   techniquement). (Les paires de substitution ne sont pas stockées
   directement, mais sont combinées dans un point de code seul.)
  </p><p>
   Si l'encodage du serveur n'est pas UTF-8, le point code Unicode identifié
   par une des ces séquences d'échappement est converti vers l'encodage actuel
   du serveur. Une erreur est renvoyée si ce n'est pas possible.
  </p></div>

### 4\.1\.2\. Constantes { id="SQL-SYNTAX-CONSTANTS" }

<div class="pgContent"><a id="id-1.5.3.5.9.2" class="indexterm"></a><p>
   Il existe trois <em class="firstterm">types implicites de constantes</em> dans
   <span class="productname">PostgreSQL</span> : les chaînes, les chaînes de
   bits et les nombres. Les constantes peuvent aussi être spécifiées avec des
   types explicites, ce qui peut activer des représentations plus précises
   et gérées plus efficacement par le système. Les constantes implicites sont
   décrites ci-dessous ; ces constantes sont discutées dans les
   sous-sections suivantes.
  </p></div>

#### 4\.1\.2\.1\. Constantes de chaînes { id="SQL-SYNTAX-STRINGS" }

<div class="pgContent"><a id="id-1.5.3.5.9.4.2" class="indexterm"></a><p>
    <a id="id-1.5.3.5.9.4.3.1" class="indexterm"></a>
    Une constante de type chaîne en SQL est une séquence arbitraire de
    caractères entourée par des guillemets simples (<code class="literal">'</code>), par
    exemple <code class="literal">'Ceci est une chaîne'</code>. Pour inclure un guillemet
    simple dans une chaîne constante, saisissez deux guillemets simples
    adjacents, par exemple <code class="literal">'Le cheval d''Anne'</code>. Notez que ce
    n'est <span class="emphasis"><em>pas</em></span> identique à un guillemet double
    (<code class="literal">"</code>).
   </p><p>
    Deux constantes de type chaîne séparées par un espace blanc <span class="emphasis"><em>avec
     au moins une nouvelle ligne</em></span> sont concaténées et traitées
    réellement comme si la chaîne avait été écrite dans une constante. Par
    exemple :
    </p></div>

```sql
SELECT 'foo'
'bar';
```

<div class="pgContent"><p>
     est équivalent à :
</p></div>

```sql
SELECT 'foobar';
```

<div class="pgContent"><p>
     mais :
</p></div>

```sql
SELECT 'foo'      'bar';
```

<div class="pgContent"><p>
     n'a pas une syntaxe valide (ce comportement légèrement bizarre est spécifié
     par le standard <acronym class="acronym">SQL</acronym> ;
     <span class="productname">PostgreSQL</span> suit le standard).
    </p></div>

#### 4\.1\.2\.2\. Constantes chaîne avec des échappements de style C { id="SQL-SYNTAX-STRINGS-ESCAPE" }

<div class="pgContent"><a id="id-1.5.3.5.9.5.2" class="indexterm"></a><a id="id-1.5.3.5.9.5.3" class="indexterm"></a><p>
     <span class="productname">PostgreSQL</span> accepte aussi les constantes de
     chaîne utilisant des échappements qui sont une extension au standard SQL.
     Une constante de type chaîne d'échappement est indiquée en écrivant la
     lettre <code class="literal">E</code> (en majuscule ou minuscule) juste avant le
     guillemet d'ouverture, par exemple <code class="literal">E'foo'</code>. (Pour
     continuer une constante de ce type sur plusieurs lignes, écrire
     <code class="literal">E</code> seulement avant le premier guillemet d'ouverture.)
     À l'intérieur d'une chaîne d'échappement, un caractère antislash
     (<code class="literal">\</code>) est géré comme une séquence d'<em class="firstterm">échappement
     avec antislash</em> du langage C. La combinaison d'antislash et du
     (ou des) caractère(s) suivant(s) représente une valeur spéciale, comme indiqué
     dans le <a class="xref" href="sql-syntax-lexical.html#SQL-BACKSLASH-TABLE" title="Tableau 4.1. Séquences d'échappements avec antislash">Tableau 4.1</a>.
    </p><div class="table" id="SQL-BACKSLASH-TABLE"><p class="title"><strong>Tableau 4.1. Séquences d'échappements avec antislash</strong></p><div class="table-contents"><table class="table" summary="Séquences d'échappements avec antislash" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Séquence d'échappement avec antislash</th><th>Interprétation</th></tr></thead><tbody><tr><td><code class="literal">\b</code></td><td>suppression</td></tr><tr><td><code class="literal">\f</code></td><td>retour en début de ligne</td></tr><tr><td><code class="literal">\n</code></td><td>saut de ligne</td></tr><tr><td><code class="literal">\r</code></td><td>saut de ligne</td></tr><tr><td><code class="literal">\t</code></td><td>tabulation</td></tr><tr><td>
         <code class="literal">\<em class="replaceable"><code>o</code></em></code>,
         <code class="literal">\<em class="replaceable"><code>oo</code></em></code>,
         <code class="literal">\<em class="replaceable"><code>ooo</code></em></code>
         (<em class="replaceable"><code>o</code></em> = 0–7)
        </td><td>valeur octale</td></tr><tr><td>
         <code class="literal">\x<em class="replaceable"><code>h</code></em></code>,
         <code class="literal">\x<em class="replaceable"><code>hh</code></em></code>
         (<em class="replaceable"><code>h</code></em> = 0–9, A–F)
        </td><td>valeur hexadécimale</td></tr><tr><td>
         <code class="literal">\u<em class="replaceable"><code>xxxx</code></em></code>,
         <code class="literal">\U<em class="replaceable"><code>xxxxxxxx</code></em></code>
         (<em class="replaceable"><code>x</code></em> = 0–9, A–F)
        </td><td>caractère Unicode hexadécimal sur 16 ou 32 bits</td></tr></tbody></table></div></div><br class="table-break" /><p>
     Tout autre caractère suivi d'un antislash est pris littéralement. Du coup,
     pour inclure un caractère antislash, écrivez deux antislashs
     (<code class="literal">\\</code>). De plus, un guillemet simple peut être inclus dans
     une chaîne d'échappement en écrivant <code class="literal">\'</code>, en plus de la
     façon normale <code class="literal">''</code>.
    </p><p>
     Il est de votre responsabilité que les séquences d'octets que vous créez,
     tout spécialement lorsque vous utilisez les échappements octaux et
     hexadécimaux, soient des caractères valides dans l'encodage du jeu de
     caractères du serveur. Une alternative utile est d'utiliser les échappements
     Unicode ou l'autre syntaxe d'échappement Unicode, expliqués dans la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS-UESCAPE" title="4.1.2.3. Constantes de chaînes avec des échappements Unicode">Section 4.1.2.3</a>; ensuite le serveur vérifiera que la
     conversion de caractères est possible.
    </p><div class="caution"><h3 class="title">Attention</h3><p>
     Si le paramètre de configuration <a class="xref" href="runtime-config-compatible.html#GUC-STANDARD-CONFORMING-STRINGS">standard_conforming_strings</a> est désactivé
     (<code class="literal">off</code>), alors <span class="productname">PostgreSQL</span>
     reconnaît les échappements antislashs dans les constantes traditionnelles
     de type chaînes et celles échappées. Néanmoins, à partir de
     <span class="productname">PostgreSQL</span> 9.1, la valeur par défaut est
     <code class="literal">on</code>, ce qui signifie que les échappements par antislash
     ne sont reconnus que dans les constantes de chaînes d'échappement. Ce
     comportement est plus proche du standard SQL, mais pourrait causer des
     problèmes aux applications qui se basent sur le comportement historique où
     les échappements par antislash étaient toujours reconnus. Pour contourner
     ce problème, vous pouvez configurer ce paramètre à <code class="literal">off</code>,
     bien qu'il soit préférable de ne plus utiliser les échappements par
     antislash. Si vous avez besoin d'un échappement par antislash pour
     représenter un caractère spécial, écrivez la chaîne fixe avec un
     <code class="literal">E</code>.
    </p><p>
     En plus de <code class="varname">standard_conforming_strings</code>, les paramètres
     de configuration <a class="xref" href="runtime-config-compatible.html#GUC-ESCAPE-STRING-WARNING">escape_string_warning</a> et <a class="xref" href="runtime-config-compatible.html#GUC-BACKSLASH-QUOTE">backslash_quote</a> imposent le traitement des antislashs dans
     les constantes de type chaîne.
    </p></div><p>
     Le caractère de code zéro ne peut pas être placé dans une constante de type
     chaîne.
    </p></div>

#### 4\.1\.2\.3\. Constantes de chaînes avec des échappements Unicode { id="SQL-SYNTAX-STRINGS-UESCAPE" }

<div class="pgContent"><a id="id-1.5.3.5.9.6.2" class="indexterm"></a><p>
     <span class="productname">PostgreSQL</span> supporte aussi un autre type de
     syntaxe d'échappement pour les chaînes qui permettent d'indiquer des
     caractères Unicode arbitraires par code. Une constante de chaîne
     d'échappement Unicode commence avec <code class="literal">U&amp;</code> (U en
     majuscule ou minuscule suivi par un « et commercial ») immédiatement suivi
     par un guillemet double d'ouverture, sans espace entre eux. Par exemple
     <code class="literal">U&amp;"foo"</code>. (Notez que c'est source d'ambiguïté avec
     l'opérateur <code class="literal">&amp;</code>. Utilisez les espaces autour de
     l'opérateur pour éviter ce problème.) À l'intérieur des guillemets, les
     caractères Unicode peuvent être indiqués dans une forme échappée en
     écrivant un antislash suivi par le code hexadécimal sur quatre chiffres
     ou, autre possibilité, un antislash suivi du signe plus suivi d'un code
     hexadécimal sur six chiffres. Par exemple, l'identificateur
     <code class="literal">'data'</code> peut être écrit ainsi :
</p><pre class="programlisting">
U&amp;'d\0061t\+000061'
    </pre><p>
    L'exemple suivant, moins trivial, écrit le mot russe <span class="quote">« <span class="quote">slon</span> »</span>
    (éléphant) en lettres cyrilliques :
    </p><pre class="programlisting">
U&amp;'\0441\043B\043E\043D'
    </pre><p>
   </p><p>
    Si un caractère d'échappement autre que l'antislash est souhaité, il peut
    être indiqué en utilisant la clause <code class="literal">UESCAPE</code>
    <a id="id-1.5.3.5.9.6.4.2" class="indexterm"></a> après la chaîne. Par
    exemple :
    </p><pre class="programlisting">
U&amp;'d!0061t!+000061' UESCAPE '!'
    </pre><p>
    Le caractère d'échappement peut être tout caractère simple autre qu'un
    chiffre hexadécimal, le signe plus, un guillemet simple ou double, ou un
    espace blanc.
   </p><p>
    Pour inclure le caractère d'échappement dans la chaîne, écrivez-la deux
    fois.
   </p><p>
    Les formes d'échappement à 4 chiffres et 6 chiffres sont utilisables pour
    spécifier les paires surrogates UTF-16 pour composer des caractères avec
    des codes points plus larges que U+FFFF, bien que la disponibilité de la
    forme à 6 chiffres la rende non nécessaire. (Les paires surrogates ne
    sont pas enregistrées directement, mais sont combinées dans un seul
    point code.)
   </p><p>
    Si l'encodage du serveur n'est pas en UTF-8, le point code Unicode
    identifié par une de ces séquences d'échappement est converti dans
    l'encodage réel du serveur ; une erreur est renvoyée quand
    la conversion n'est pas possible.
   </p><p>
    De plus, la syntaxe d'échappement de l'Unicode pour les constantes de
    chaînes fonctionne seulement quand le paramètre de configuration <a class="xref" href="runtime-config-compatible.html#GUC-STANDARD-CONFORMING-STRINGS">standard_conforming_strings</a> est activé. Dans le cas
    contraire, cette syntaxe est confuse pour les clients qui analysent les
    instructions SQL, au point que cela pourrait amener des injections SQL et
    des problèmes de sécurité similaires. Si le paramètre est désactivé, cette
    syntaxe sera rejetée avec un message d'erreur.
   </p></div>

#### 4\.1\.2\.4\. Constantes de chaînes avec guillemet dollar { id="SQL-SYNTAX-DOLLAR-QUOTING" }

<div class="pgContent"><a id="id-1.5.3.5.9.7.2" class="indexterm"></a><p>
    Alors que la syntaxe standard pour la spécification des constantes de
    chaînes est généralement agréable, elle peut être difficile à comprendre
    quand la chaîne désirée contient un grand nombre de guillemets simples
    car chacun d'entre eux doit être doublé. Pour permettre la
    saisie de requêtes plus lisibles dans de telles situations,
    <span class="productname">PostgreSQL</span> fournit une autre façon, appelée
    <span class="quote">« <span class="quote">guillemet dollar</span> »</span>, pour écrire des constantes de chaînes.
    Une constante de chaîne avec guillemet dollar consiste en un signe
    dollar (<code class="literal">$</code>), une <span class="quote">« <span class="quote">balise</span> »</span> optionnelle
    de zéro ou plus de caractères, un autre signe dollar, une séquence
    arbitraire de caractères qui constitue le contenu de la chaîne, un signe
    dollar, la même balise et un signe dollar. Par exemple, voici deux façons
    de spécifier la chaîne <span class="quote">« <span class="quote">Le cheval d'Anne</span> »</span> en utilisant les
    guillemets dollar :
    </p><pre class="programlisting">$$Le cheval d'Anne$$
$UneBalise$Le cheval d'Anne$UneBalise$</pre><p>
       Notez qu'à l'intérieur de la chaîne avec guillemet dollar, les guillemets
       simples peuvent être utilisés sans devoir être échappés. En fait, aucun
       caractère à l'intérieur d'une chaîne avec guillemet dollar n'a besoin
       d'être échappé : le contenu est toujours écrit littéralement. Les
       antislashs ne sont pas spéciaux, pas plus que les signes dollar, sauf
       s'ils font partie d'une séquence correspondant à la balise ouvrante.
     </p><p>
       Il est possible d'imbriquer les constantes de chaînes avec guillemets
       dollar en utilisant différentes balises pour chaque niveau d'imbrication.
       Ceci est habituellement utilisé lors de l'écriture de définition de
       fonctions. Par exemple :
     </p><pre class="programlisting">$fonction$
BEGIN
  RETURN ($1 ~ $q$[\t\r\n\v\\]$q$);
END;
$fonction$</pre><p>
       Dans cet exemple, la séquence <code class="literal">$q$[\t\r\n\v\\]$q$</code>
       représente une chaîne constante avec guillemet dollar
       <code class="literal">[\t\r\n\v\\]</code>, qui sera reconnue quand le corps de la
       fonction est exécuté par <span class="productname">PostgreSQL</span>. Mais
       comme la séquence ne correspond pas au délimiteur
       <code class="literal">$fonction$</code>, il s'agit juste de quelques caractères à
       l'intérieur de la constante pour ce qu'en sait la chaîne externe.
     </p><p>
      La balise d'une chaîne avec guillemets dollar, si elle existe, suit les
      mêmes règles qu'un identificateur sans guillemets, sauf qu'il ne peut
      pas contenir de signes dollar. Les balises sont sensibles à la casse,
      du coup <code class="literal">$balise$Contenu de la chaîne$balise$</code> est
      correct, mais <code class="literal">$BALISE$Contenu de la chaîne$balise$</code> ne
      l'est pas.
     </p><p>
      Une chaîne avec guillemets dollar suivant un mot clé ou un identificateur
      doit en être séparée par un espace blanc ; sinon, le délimiteur du
      guillemet dollar serait pris comme faisant partie de l'identificateur
      précédent.
     </p><p>
      Le guillemet dollar ne fait pas partie du standard SQL, mais c'est un
      moyen bien plus agréable pour écrire des chaînes constantes que
      d'utiliser la syntaxe des guillemets simples, bien que compatible avec
      le standard. Elle est particulièrement utile  pour représenter des
      constantes de type chaîne à l'intérieur d'autres constantes, comme cela
      est souvent le cas avec les définitions de fonctions. Avec la syntaxe des
      guillemets simples, chaque antislash dans l'exemple précédent devrait
      avoir été écrit avec quatre antislashs, ce qui sera réduit à deux
      antislashs dans l'analyse de la constante originale, puis à un lorsque
      la constante interne est analysée de nouveau lors de l'exécution de la
      fonction.
     </p></div>

#### 4\.1\.2\.5\. Constantes de chaînes de bits { id="SQL-SYNTAX-BIT-STRINGS" }

<div class="pgContent"><a id="id-1.5.3.5.9.8.2" class="indexterm"></a><p>
     Les constantes de chaînes de bits ressemblent aux constantes de chaînes
     standard avec un <code class="literal">B</code> (majuscule ou minuscule) juste
     avant le guillemet du début (sans espace blanc), c'est-à-dire
     <code class="literal">B'1001'</code>. Les seuls caractères autorisés dans les
     constantes de type chaîne de bits sont <code class="literal">0</code> et
     <code class="literal">1</code>.
    </p><p>
     Les constantes de chaînes de bits peuvent aussi être spécifiées en
     notation hexadécimale en utilisant un <code class="literal">X</code> avant (minuscule
     ou majuscule), c'est-à-dire <code class="literal">X'1FF'</code>. Cette notation est
     équivalente à une constante de chaîne de bits avec quatre chiffres binaires
     pour chaque chiffre hexadécimal.
    </p><p>
     Les deux formes de constantes de chaînes de bits peuvent être continuées
     sur plusieurs lignes de la même façon que les constantes de chaînes
     habituelles. Le guillemet dollar ne peut pas être utilisé dans une
     constante de chaîne de bits.
    </p></div>

#### 4\.1\.2\.6\. Constantes numériques { id="SQL-SYNTAX-CONSTANTS-NUMERIC" }

<div class="pgContent"><a id="id-1.5.3.5.9.9.2" class="indexterm"></a><p>
     Les constantes numériques sont acceptées dans ces formes générales :
</p><pre class="synopsis"><em class="replaceable"><code>chiffres</code></em>
<em class="replaceable"><code>chiffres</code></em>.[<span class="optional"><em class="replaceable"><code>chiffres</code></em></span>][<span class="optional">e[<span class="optional">+-</span>]<em class="replaceable"><code>chiffres</code></em></span>]
[<span class="optional"><em class="replaceable"><code>chiffres</code></em></span>].<em class="replaceable"><code>chiffres</code></em>[<span class="optional">e[<span class="optional">+-</span>]<em class="replaceable"><code>chiffres</code></em></span>]
<em class="replaceable"><code>chiffres</code></em>e[<span class="optional">+-</span>]<em class="replaceable"><code>chiffres</code></em>
    </pre><p>
    où <em class="replaceable"><code>chiffres</code></em> est un ou plusieurs chiffres
    décimaux (de 0 à 9). Au moins un chiffre doit être avant ou après le point
    décimal, s'il est utilisé. Au moins un chiffre doit suivre l'indicateur
    d'exponentielle (<code class="literal">e</code>), s'il est présent. Il ne peut pas
    y avoir d'espaces ou d'autres caractères imbriqués dans la constante, sauf
    pour les tirets bas, qui peuvent être utilisé pour un groupement visuel
    comme indiqué ci-dessous. Notez
    que tout signe plus ou moins en avant n'est pas considéré comme faisant
    part de la constante ; il est un opérateur appliqué à la constante.
   </p><p>
    Voici quelques exemples de constantes numériques valides :
    </p><div class="literallayout"><p>42<br />
     3.5<br />
     4.<br />
     .001<br />
     5e2<br />
     1.925e-3<br />
    </p></div><p>
   </p><p>
     De plus, des constantes d'entiers non décimaux sont acceptées sous cette
     forme :
</p><pre class="synopsis">
0x<em class="replaceable"><code>chiffreshex</code></em>
0o<em class="replaceable"><code>chiffresoct</code></em>
0b<em class="replaceable"><code>chiffresbin</code></em>
</pre><p>
     où <em class="replaceable"><code>chiffreshex</code></em> est un ou plusieurs chiffres
     hexadécimaux (0-9, A-F), <em class="replaceable"><code>chiffresoct</code></em> est un ou
     plusieurs chiffres octaux, et <em class="replaceable"><code>chiffresbin</code></em>
     est un ou plusieurs chiffres binaires (0 ou 1). Les chiffres hexadécimaux
     et les Hexadecimal digits and the préfixes de base peuvent être en
     minuscule ou en majuscule. Notez que seuls les entiers peuvent avoir des
     formes non décimales. Ce n'est pas le cas pour les nombres à virgule.
    </p><p>
     Voici quelques exemples d'entiers non décimaux valides :
</p><div class="literallayout"><p><br />
0b100101<br />
0B10011001<br />
0o273<br />
0O755<br />
0x42f<br />
0XFFFF<br />
</p></div><p>
    </p><p>
     Pour un groupement visuel, des tirets bas peuvent être insérés entre les
     chiffres. Ils n'ont pas d'effet sur la valeur de la constante. Par
     exemple :
</p><div class="literallayout"><p><br />
1_500_000_000<br />
0b10001000_00000000<br />
0o_1_755<br />
0xFFFF_FFFF<br />
1.618_034<br />
</p></div><p>
     Les tirets bas ne sont pas autorisés au début ou à la fin d'une constante
     numérique ou d'un ensemble de chiffres (c'est-à-dire immédiatement avant
     ou après une constante numérique ou après le point décimal ou le marqueur
     d'exposant), et plus d'un tiret bas à la suite n'est pas autorisé.
    </p><p>
    <a id="id-1.5.3.5.9.9.8.1" class="indexterm"></a>
    <a id="id-1.5.3.5.9.9.8.2" class="indexterm"></a>
    <a id="id-1.5.3.5.9.9.8.3" class="indexterm"></a>
    Une constante numérique ne contenant ni un point décimal ni un exposant est
    tout d'abord présumée du type <code class="type">integer</code> si sa valeur est
    contenue dans le type <code class="type">integer</code> (32 bits) ; sinon, il est
    présumé de type <code class="type">bigint</code> si sa valeur entre dans un type
    <code class="type">bigint</code> (64 bits) ; sinon, il est pris pour un type
    <code class="type">numeric</code>. Les constantes contenant des points décimaux et/ou des
    exposants sont toujours présumées de type <code class="type">numeric</code>.
   </p><p>
    Le type de données affecté initialement à une constante numérique est
    seulement un point de départ pour les algorithmes de résolution de types.
    Dans la plupart des cas, la constante sera automatiquement convertie dans
    le type le plus approprié suivant le contexte. Si nécessaire, vous pouvez
    forcer l'interprétation d'une valeur numérique sur un type de données
    spécifique en la convertissant. <a id="id-1.5.3.5.9.9.9.1" class="indexterm"></a> Par exemple, vous pouvez forcer une valeur
    numérique à être traitée comme un type <code class="type">real</code>
    (<code class="type">float4</code>) en écrivant :

    </p><pre class="programlisting">REAL '1.23'  -- style chaîne
1.23::REAL   -- style PostgreSQL (historique)</pre><p>

      Ce sont en fait des cas spéciaux des notations de conversion générales
      discutées après.
     </p></div>

#### 4\.1\.2\.7\. Constantes d'autres types { id="SQL-SYNTAX-CONSTANTS-GENERIC" }

<div class="pgContent"><a id="id-1.5.3.5.9.10.2" class="indexterm"></a><p>
     Une constante de type arbitraire peut être saisie en utilisant une des
     notations suivantes :
</p><pre class="synopsis"><em class="replaceable"><code>type</code></em> '<em class="replaceable"><code>chaîne</code></em>'
'<em class="replaceable"><code>chaîne</code></em>'::<em class="replaceable"><code>type</code></em>
CAST ( '<em class="replaceable"><code>chaîne</code></em>' AS <em class="replaceable"><code>type</code></em> )</pre><p>
     Le texte de la chaîne constante est passé dans la routine de conversion
     pour le type appelé <em class="replaceable"><code>type</code></em>. Le résultat est une
     constante du type indiqué. La conversion explicite de type peut être omise
     s'il n'y a pas d'ambiguïté sur le type de la constante (par exemple,
     lorsqu'elle est affectée directement à une colonne de la table), auquel
     cas elle est convertie automatiquement.
    </p><p>
     La constante chaîne peut être écrite en utilisant soit la notation SQL
     standard soit les guillemets dollar.
    </p><p>
     Il est aussi possible de spécifier une conversion de type en utilisant une
     syntaxe style fonction :
</p><pre class="synopsis"><em class="replaceable"><code>nom_type</code></em> ( '<em class="replaceable"><code>chaîne</code></em>' )</pre><p>
     mais tous les noms de type ne peuvent pas être utilisés ainsi ; voir
     la <a class="xref" href="sql-expressions.html#SQL-SYNTAX-TYPE-CASTS" title="4.2.9. Conversions de type">Section 4.2.9</a> pour plus de détails.
    </p><p>
     Les syntaxes <code class="literal">::</code>, <code class="literal">CAST()</code> et d'appels
     de fonctions sont aussi utilisables pour spécifier les conversions de
     type à l'exécution d'expressions arbitraires, comme discuté dans la <a class="xref" href="sql-expressions.html#SQL-SYNTAX-TYPE-CASTS" title="4.2.9. Conversions de type">Section 4.2.9</a>. Pour éviter une ambiguïté syntaxique,
     la syntaxe <code class="literal"><em class="replaceable"><code>type</code></em>
     '<em class="replaceable"><code>chaîne</code></em>'</code> peut seulement être utilisée
     pour spécifier le type d'une constante. Une autre restriction sur
     la syntaxe <code class="literal"><em class="replaceable"><code>type</code></em>
     '<em class="replaceable"><code>chaîne</code></em>'</code> est qu'elle ne fonctionne pas
     pour les types de tableau ; utilisez <code class="literal">::</code> ou
     <code class="literal">CAST()</code> pour spécifier le type d'une constante de type
     tableau.
    </p><p>
     La syntaxe de <code class="literal">CAST()</code> est conforme au standard SQL. La
     syntaxe <code class="literal"><em class="replaceable"><code>type</code></em>
     '<em class="replaceable"><code>chaine</code></em>'</code> est une généralisation du
     standard : SQL spécifie cette syntaxe uniquement pour quelques types
     de données, mais <span class="productname">PostgreSQL</span> l'autorise pour tous
     les types. La syntaxe <code class="literal">::</code> est un usage historique dans
     <span class="productname">PostgreSQL</span>, comme l'est la syntaxe d'appel de
     fonction.
    </p></div>

### 4\.1\.3\. Opérateurs { id="SQL-SYNTAX-OPERATORS" }

<div class="pgContent"><a id="id-1.5.3.5.10.2" class="indexterm"></a><p>
    Un nom d'opérateur est une séquence d'au plus <code class="symbol">NAMEDATALEN</code>-1
    (63 par défaut) caractères provenant de la liste suivante :
</p><div class="literallayout"><p>+ - * / &lt; &gt; = ~ ! @ # % ^ &amp; | ` ?</p></div><p>

    Néanmoins, il existe quelques restrictions sur les noms d'opérateurs :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       <code class="literal">--</code> et <code class="literal">/*</code> ne peuvent pas apparaître
       quelque part dans un nom d'opérateur, car ils seront pris pour le début
       d'un commentaire.
      </p></li><li class="listitem"><p>
       Un nom d'opérateur à plusieurs caractères ne peut pas finir avec
       <code class="literal">+</code> ou <code class="literal">-</code>, sauf si le nom contient
       aussi un de ces caractères :
</p><div class="literallayout"><p>~ ! @ # % ^ &amp; | ` ?</p></div><p>
       Par exemple, <code class="literal">@-</code> est un nom d'opérateur autorisé, mais
       <code class="literal">*-</code> ne l'est pas. Cette restriction permet à
       <span class="productname">PostgreSQL</span> d'analyser des requêtes compatibles
       avec SQL sans requérir des espaces entre les jetons.
      </p></li></ul></div><p>
   </p><p>
    Lors d'un travail avec des noms d'opérateurs ne faisant pas partie du
    standard SQL, vous aurez habituellement besoin de séparer les opérateurs
    adjacents avec des espaces pour éviter toute ambiguïté. Par exemple, si
    vous avez défini un opérateur préfixe nommé <code class="literal">@</code>,
    vous ne pouvez pas écrire <code class="literal">X*@Y</code> ; vous devez écrire
    <code class="literal">X* @Y</code> pour vous assurer que
    <span class="productname">PostgreSQL</span> le lit comme deux noms d'opérateurs,
    et non pas comme un seul.
   </p></div>

### 4\.1\.4\. Caractères spéciaux { id="SQL-SYNTAX-SPECIAL-CHARS" }

<div class="pgContent"><p>
   Quelques caractères non alphanumériques ont une signification spéciale,
   différente de celle d'un opérateur. Les détails sur leur utilisation sont
   disponibles à l'endroit où l'élément de syntaxe respectif est décrit. Cette
   section existe seulement pour avertir de leur existence et pour résumer le
   but de ces caractères.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Un signe dollar (<code class="literal">$</code>) suivi de chiffres est utilisé pour
      représenter un paramètre de position dans le corps de la définition d'une
      fonction ou d'une instruction préparée. Dans d'autres contextes, le signe
      dollar pourrait faire partie d'un identificateur ou d'une constante de
      type chaîne utilisant le dollar comme guillemet.
     </p></li><li class="listitem"><p>
      Les parenthèses (<code class="literal">()</code>) ont leur signification habituelle
      pour grouper leurs expressions et renforcer la précédence. Dans certains
      cas, les parenthèses sont requises, car faisant partie de la syntaxe d'une
      commande SQL particulière.
     </p></li><li class="listitem"><p>
      Les crochets (<code class="literal">[]</code>) sont utilisés pour sélectionner les
      éléments d'un tableau. Voir la <a class="xref" href="arrays.html" title="8.15. Tableaux">Section 8.15</a> pour plus
      d'informations sur les tableaux.
     </p></li><li class="listitem"><p>
      Les virgules (<code class="literal">,</code>) sont utilisées dans quelques
      constructions syntaxiques pour séparer les éléments d'une liste.
     </p></li><li class="listitem"><p>
      Le point-virgule (<code class="literal">;</code>) termine une commande SQL. Il ne
      peut pas apparaître quelque part dans une commande, sauf à l'intérieur
      d'une constante de type chaîne ou d'un identificateur entre guillemets.
     </p></li><li class="listitem"><p>
      Le caractère deux points (<code class="literal">:</code>) est utilisé pour
      sélectionner des <span class="quote">« <span class="quote">morceaux</span> »</span> de tableaux (voir la <a class="xref" href="arrays.html" title="8.15. Tableaux">Section 8.15</a>). Dans certains dialectes SQL (tel que le SQL embarqué),
      il est utilisé pour préfixer les noms de variables.
     </p></li><li class="listitem"><p>
      L'astérisque (<code class="literal">*</code>) est utilisé dans certains contextes
      pour indiquer tous les champs de la ligne d'une table ou d'une valeur
      composite. Elle a aussi une signification spéciale lorsqu'elle est
      utilisée comme argument d'une fonction d'agrégat. Cela signifie que
      l'agrégat ne requiert pas de paramètre explicite.
     </p></li><li class="listitem"><p>
      Le point (<code class="literal">.</code>) est utilisé dans les constantes numériques
      et pour séparer les noms de schéma, table et colonne.
     </p></li></ul></div><p>

   </p></div>

### 4\.1\.5\. Commentaires { id="SQL-SYNTAX-COMMENTS" }

<div class="pgContent"><a id="id-1.5.3.5.12.2" class="indexterm"></a><p>
    Un commentaire est une séquence de caractères commençant avec deux tirets
    et s'étendant jusqu'à la fin de la ligne, par exemple :
</p></div>

```sql
-- Ceci est un commentaire standard en SQL
```

<div class="pgContent"><p>
   </p><p>
    Autrement, les blocs de commentaires style C peuvent être utilisés :
</p></div>

```sql
/* commentaires multilignes
 * et imbriqués: /* bloc de commentaire imbriqué */
 */
```

<div class="pgContent"><p>
    où le commentaire commence avec <code class="literal">/*</code> et s'étend jusqu'à
    l'occurrence de <code class="literal">*/</code>. Ces blocs de commentaires
    s'imbriquent, comme spécifié dans le standard SQL, mais pas comme dans le
    langage C. De ce fait, vous pouvez commenter des blocs importants de code
    pouvant contenir des blocs de commentaires déjà existants.
   </p><p>
    Un commentaire est supprimé du flux en entrée avant une analyse plus poussée
    de la syntaxe et est remplacé par un espace blanc.
   </p></div>

### 4\.1\.6\. Précédence d'opérateurs { id="SQL-PRECEDENCE" }

<div class="pgContent"><a id="id-1.5.3.5.13.2" class="indexterm"></a><p>
    Le <a class="xref" href="sql-syntax-lexical.html#SQL-PRECEDENCE-TABLE" title="Tableau 4.2. Précédence des opérateurs (du plus haut vers le plus bas)">Tableau 4.2</a> affiche la précédence et
    l'associativité des opérateurs dans <span class="productname">PostgreSQL</span>.
    La plupart des opérateurs ont la même précédence et sont associatifs par la
    gauche. La précédence et l'associativité des opérateurs sont codées en dur
    dans l'analyseur. Ajoutez des parenthèses si vous voulez qu'une expression
    avec plusieurs opérateurs soit analysée d'une autre façon que celle que
    les règles de précédence auraient impliquées.
   </p><div class="table" id="SQL-PRECEDENCE-TABLE"><p class="title"><strong>Tableau 4.2. Précédence des opérateurs (du plus haut vers le plus bas)</strong></p><div class="table-contents"><table class="table" summary="Précédence des opérateurs (du plus haut vers le plus bas)" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Opérateur/Élément</th><th>Associativité</th><th>Description</th></tr></thead><tbody><tr><td><code class="token">.</code></td><td>gauche</td><td>séparateur de noms de table et de colonne</td></tr><tr><td><code class="token">::</code></td><td>gauche</td><td>conversion de type,
        style <span class="productname">PostgreSQL</span></td></tr><tr><td><code class="token">[</code> <code class="token">]</code></td><td>gauche</td><td>sélection d'un élément d'un tableau</td></tr><tr><td><code class="token">+</code> <code class="token">-</code></td><td>droite</td><td>plus unaire, moins unaire</td></tr><tr><td><code class="token">COLLATE</code></td><td>gauche</td><td>sélection de collation</td></tr><tr><td><code class="token">AT</code></td><td>gauche</td><td><code class="literal">AT TIME ZONE</code>, <code class="literal">AT LOCAL</code></td></tr><tr><td><code class="token">^</code></td><td>gauche</td><td>exposant</td></tr><tr><td><code class="token">*</code> <code class="token">/</code> <code class="token">%</code></td><td>gauche</td><td>multiplication, division, modulo</td></tr><tr><td><code class="token">+</code> <code class="token">-</code></td><td>gauche</td><td>addition, soustraction</td></tr><tr><td>(autres opérateurs)</td><td>gauche</td><td>tout autre opérateur natif ou défini par l'utilisateur</td></tr><tr><td><code class="token">BETWEEN</code> <code class="token">IN</code> <code class="token">LIKE</code> <code class="token">ILIKE</code> <code class="token">SIMILAR</code></td><td> </td><td>intervalle contenu, recherche d'appartenance, correspondance de chaîne</td></tr><tr><td><code class="token">&lt;</code> <code class="token">&gt;</code> <code class="token">=</code> <code class="token">&lt;=</code> <code class="token">&gt;=</code> <code class="token">&lt;&gt;</code>
</td><td> </td><td>opérateurs de comparaison</td></tr><tr><td><code class="token">IS</code> <code class="token">ISNULL</code> <code class="token">NOTNULL</code></td><td> </td><td><code class="literal">IS TRUE</code>, <code class="literal">IS FALSE</code>, <code class="literal">IS
       NULL</code>, <code class="literal">IS DISTINCT FROM</code>, etc</td></tr><tr><td><code class="token">NOT</code></td><td>droite</td><td>négation logique</td></tr><tr><td><code class="token">AND</code></td><td>gauche</td><td>conjonction logique</td></tr><tr><td><code class="token">OR</code></td><td>gauche</td><td>disjonction logique</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Notez que les règles de précédence des opérateurs s'appliquent aussi aux
    opérateurs définis par l'utilisateur qui ont le même nom que les opérateurs
    internes mentionnés ici. Par exemple, si vous définissez un opérateur
    <span class="quote">« <span class="quote">+</span> »</span> pour un type de données personnalisé, il aura la même
    précédence que l'opérateur interne <span class="quote">« <span class="quote">+</span> »</span>, peu importe ce que fait
    le vôtre.
   </p><p>
    Lorsqu'un nom d'opérateur qualifié par un schéma est utilisé dans la syntaxe
    <code class="literal">OPERATOR</code>, comme dans :
</p></div>

```sql
SELECT 3 OPERATOR(pg_catalog.+) 4;
```

<div class="pgContent"><p>
    la construction <code class="literal">OPERATOR</code> est prise pour avoir la
    précédence par défaut affichée dans le <a class="xref" href="sql-syntax-lexical.html#SQL-PRECEDENCE-TABLE" title="Tableau 4.2. Précédence des opérateurs (du plus haut vers le plus bas)">Tableau 4.2</a>
    pour les opérateurs <span class="quote">« <span class="quote">autres</span> »</span>. Ceci est vrai, quel que soit le nom
    spécifique de l'opérateur apparaissant à l'intérieur de
    <code class="literal">OPERATOR()</code>.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Les versions de <span class="productname">PostgreSQL</span> antérieures à la
     9.5 utilisaient des règles de précédence différentes pour les opérateurs.
     En particulier, <code class="token">&lt;=</code> <code class="token">&gt;=</code> et
     <code class="token">&lt;&gt;</code> étaient traités comme des opérateurs
     génériques ; les tests <code class="literal">IS</code> avaient une priorité
     supérieure ; <code class="literal">NOT BETWEEN</code> et les constructions qui
     en découlent agissaient de façon incohérente, ayant dans certains cas la
     précédence de <code class="literal">NOT</code> plutôt que de
     <code class="literal">BETWEEN</code>. Ces règles étaient modifiées pour un meilleur
     accord avec le standard SQL et pour réduire la configuration d'un
     traitement incohérent de constructions équivalentes logiquement. Dans la
     plupart des cas, ces changements ne résulteront pas en un changement de
     comportement. Il peut arriver que des échecs du type <span class="quote">« <span class="quote">opérateur
     inconnu</span> »</span> surviennent, auquel cas un ajout de parenthèses devrait
     corriger le problème. Néanmoins, il existe des cas particuliers où une
     requête pourrait voir son comportement changé sans qu'une erreur
     d'analyse soit renvoyée.
    </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-syntax.html" title="Chapitre 4. Syntaxe SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 4. Syntaxe SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-syntax.html" title="Chapitre 4. Syntaxe SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-syntax-lexical.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-expressions.html" title="4.2. Expressions de valeurs">4.2. Expressions de valeurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-syntax-lexical.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/syntax.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
