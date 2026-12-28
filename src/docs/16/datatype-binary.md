---
title: "8.4. Types de données binaires"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types de données binaires</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-binary.html">18</a> / <a href="../17/datatype-binary.html">17</a> / <strong>16</strong> / <a href="../15/datatype-binary.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datatype-character.html" title="8.3. Types caractère"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.3. Types caractère</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-binary.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-datetime.html" title="8.5. Types date/heure">8.5. Types date/heure <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.4\. Types de données binaires { id="DATATYPE-BINARY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-binary.html#DATATYPE-BINARY-BYTEA-HEX-FORMAT">8.4.1. Le format hexadécimal <code class="type">bytea</code></a></span></dt><dt><span class="sect2"><a href="datatype-binary.html#DATATYPE-BINARY-BYTEA-ESCAPE-FORMAT">8.4.2. Le format d'échappement <code class="type">bytea</code></a></span></dt></dl></div><a id="id-1.5.7.12.2" class="indexterm"></a><a id="id-1.5.7.12.3" class="indexterm"></a><p>
    Le type de données <code class="type">bytea</code> permet de stocker des chaînes
    binaires ; voir le <a class="xref" href="datatype-binary.html#DATATYPE-BINARY-TABLE" title="Tableau 8.6. Types de données binaires">Tableau 8.6</a>.
   </p><div class="table" id="DATATYPE-BINARY-TABLE"><p class="title"><strong>Tableau 8.6. Types de données binaires</strong></p><div class="table-contents"><table class="table" summary="Types de données binaires" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Espace de stockage</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">bytea</code></td><td>un à quatre octets plus la taille de la chaîne binaire à stocker</td><td>Chaîne binaire de longueur variable</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Une chaîne binaire est une séquence d'octets. Les chaînes binaires
    se distinguent des chaînes de caractères de deux façons :
    tout d'abord, les chaînes binaires permettent de stocker des octets de
    valeurs zéro ainsi que les autres caractères <span class="quote">« <span class="quote">non imprimables</span> »</span>
    (habituellement, les octets en dehors de l'intervalle décimal de 32 à
    126). Les chaînes de caractères interdisent les octets de valeur zéro et
    interdisent aussi toute valeur d'octet ou séquence d'octets invalide
    selon l'encodage sélectionné pour la base
    de données. Ensuite, les opérations sur les chaînes binaires traitent
    réellement les octets alors que le traitement de chaînes de caractères
    dépend de la configuration de la locale. En résumé, les chaînes binaires
    sont appropriées pour le stockage de données que le développeur considère
    comme des <span class="quote">« <span class="quote">octets bruts</span> »</span>, alors que les chaînes de caractères sont
    appropriées pour le stockage de texte.
   </p><p>
    Le type <code class="type">bytea</code> accepte deux formats en entrée et en
    sortie  le format <span class="quote">« <span class="quote">hex</span> »</span> et le format historique de
    <span class="productname">PostgreSQL</span>, <span class="quote">« <span class="quote">escape</span> »</span>. Les deux
    sont acceptés en entrée. Le format de sortie dépend du paramètre de
    configuration <a class="xref" href="runtime-config-client.html#GUC-BYTEA-OUTPUT">bytea_output</a> ; ce dernier
    sélectionne par défaut le format hexadécimal. (Notez que le format
    hexadécimal est disponible depuis <span class="productname">PostgreSQL</span>
    9.0 ; les versions antérieures et certains outils ne le comprennent
    pas.)
   </p><p>
    Le standard <acronym class="acronym">SQL</acronym> définit un type de chaîne binaire
    différent, appelé <code class="type">BLOB</code> ou <code class="type">BINARY LARGE OBJECT</code>.
    Le format en entrée est différent du <code class="type">bytea</code>, mais les fonctions
    et opérateurs fournis sont pratiquement les mêmes.
   </p></div>

### 8\.4\.1\. Le format hexadécimal <code class="type">bytea</code> { id="DATATYPE-BINARY-BYTEA-HEX-FORMAT" }

<div class="pgContent"><p>
    Le format <span class="quote">« <span class="quote">hex</span> »</span> code les données binaires sous la forme de
    deux chiffres hexadécimaux par octet, le plus significatif en premier. La
    chaîne complète est précédée par la séquence <code class="literal">\x</code> (pour
    la distinguer du format d'échappement). Dans certains cas, l'antislash
    initial peut avoir besoin d'être échappé par un doublage du caractère
    (voir <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS" title="4.1.2.1. Constantes de chaînes">Section 4.1.2.1</a>). En saisie, les chiffres
    hexadécimaux peuvent être soit en majuscules, soit en minuscules, et les
    espaces blancs sont permis entre les paires de chiffres (mais pas à
    l'intérieur d'une paire ni dans la séquence <code class="literal">\x</code> de
    début). Le format hexadécimal est compatible avec une grande variété
    d'applications et de protocoles externes, et il a tendance à être plus
    rapide à convertir que le format d'échappement. Son utilisation est donc
    préférée.
   </p><p>
    Exemple :
</p></div>

```sql
SET bytea_output = 'hex';

SELECT '\xDEADBEEF'::bytea;
   bytea
------------
 \xdeadbeef
    
```

<div class="pgContent"><p>
   </p></div>

### 8\.4\.2\. Le format d'échappement <code class="type">bytea</code> { id="DATATYPE-BINARY-BYTEA-ESCAPE-FORMAT" }

<div class="pgContent"><p>
    Le format d'échappement (<span class="quote">« <span class="quote">escape</span> »</span>) est le format traditionnel
    de <span class="productname">PostgreSQL</span> pour le type <code class="type">bytea</code>.
    Son approche est de représenter une chaîne binaire comme un séquence de
    caractères ASCII et de convertir les données qui ne peuvent pas être
    représentées en ASCII en une séquence spéciale d'échappement. Si, du point
    de vue de l'application, représenter les octets sous la forme de
    caractères revêt un sens, alors cette représentation est intéressante. En
    pratique, c'est généralement source de confusion, car cela diminue la
    distinction entre chaînes binaires et chaînes textuelles. De plus, le
    mécanisme particulier de l'échappement qui a été choisi est quelque peu
    complexe.
    Donc ce format devrait probablement être évité pour la plupart des
    nouvelles applications.
   </p><p>
    Lors de la saisie de valeurs <code class="type">bytea</code> dans le format
    d'échappement, les octets de certaines valeurs <span class="emphasis"><em>doivent</em></span>
    être échappés alors que les autres valeurs d'octets
    <span class="emphasis"><em>peuvent</em></span> être échappés. En général, pour échapper un
    octet, il suffit de le convertir dans sa valeur octale composée de trois
    chiffres et de la faire précéder d'un antislash (ou de deux antislashs s'il
    faut utiliser la syntaxe d'échappement de chaînes). L'antislash lui-même
    (octet en valeur décimal, 92) peut alternativement être représenté par un double antislash.
    Le <a class="xref" href="datatype-binary.html#DATATYPE-BINARY-SQLESC" title="Tableau 8.7. Octets littéraux bytea à échapper">Tableau 8.7</a>
    affiche les caractères qui doivent être échappés et donne les séquences
    d'échappement possibles.
   </p><div class="table" id="DATATYPE-BINARY-SQLESC"><p class="title"><strong>Tableau 8.7. Octets littéraux <code class="type">bytea</code> à échapper</strong></p><div class="table-contents"><table class="table" summary="Octets littéraux bytea à échapper" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /><col class="col4" /><col class="col5" /></colgroup><thead><tr><th>Valeur décimale de l'octet</th><th>Description</th><th>Représentation échappée en entrée</th><th>Exemple</th><th>Représentation hexadécimale</th></tr></thead><tbody><tr><td>0</td><td>octet zéro</td><td><code class="literal">'\000'</code></td><td><code class="literal">'\000'::bytea;</code></td><td><code class="literal">\x00</code></td></tr><tr><td>39</td><td>apostrophe</td><td><code class="literal">''''</code> ou <code class="literal">'\047'</code></td><td><code class="literal">''''::bytea;</code></td><td><code class="literal">\x27</code></td></tr><tr><td>92</td><td>antislash</td><td><code class="literal">'\\'</code> or <code class="literal">'\134'</code></td><td><code class="literal">'\\'::bytea;</code></td><td><code class="literal">\x5c</code></td></tr><tr><td>de 0 à 31 et de 127 à 255</td><td>octets <span class="quote">« <span class="quote">non affichables</span> »</span></td><td><code class="literal">'\<em class="replaceable"><code>xxx'</code></em></code> (valeur octale)</td><td><code class="literal">'\001'::bytea;</code></td><td><code class="literal">\x01</code></td></tr></tbody></table></div></div><br class="table-break" /><p>
    La nécessité d'échapper les octets <span class="emphasis"><em>non affichables</em></span>
    dépend des paramétrages de la locale. Il est parfois possible de s'en
    sortir sans échappement.
   </p><p>
    La raison pour laquelle les guillemets simples doivent être doublés, comme
    indiqué dans <a class="xref" href="datatype-binary.html#DATATYPE-BINARY-SQLESC" title="Tableau 8.7. Octets littéraux bytea à échapper">Tableau 8.7</a>, est que cela est
    vrai pour toute chaîne litérale dans une commande SQL. L'analyseur
    générique des chaînes litérales utilise les guillemets simples externes et
    réduit toute paire de guillemets simples en un seul caractère. La fonction
    en entrée du type <code class="type">bytea</code> ne voit qu'un guillemet simple, qu'il
    traire comme un caractère standard. Néanmoins, la fonction en entrée du
    type <code class="type">bytea</code> traite les antislashs de façon spéciale et les
    autres comportements montrés dans <a class="xref" href="datatype-binary.html#DATATYPE-BINARY-SQLESC" title="Tableau 8.7. Octets littéraux bytea à échapper">Tableau 8.7</a>
    sont implémentés par cette fonction.
   </p><p>
    Dans certains contextes, les antislashs doivent être doublés par rapport à
    ce qui est montré ci-dessus car l'analyseur générique de chaîne litérale
    réduira aussi les paires d'antislashs en un seul caractère de
    données ; voir <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS" title="4.1.2.1. Constantes de chaînes">Section 4.1.2.1</a>.
   </p><p>
    Les octets <code class="type">Bytea</code> sont affichés par défaut dans le format
    <code class="literal">hex</code>. Si vous modifiez <a class="xref" href="runtime-config-client.html#GUC-BYTEA-OUTPUT">bytea_output</a> à <code class="literal">escape</code>, les octets
    <span class="quote">« <span class="quote">non affichables</span> »</span> sont convertis dans leur équivalent sous la
    forme d'une valeur octale à trois chiffres et précédé d'un antislash. La
    plupart des octets <span class="quote">« <span class="quote">affichables</span> »</span> sont affichés dans leur
    représentation standard pour le jeu de caractères du client :

    </p></div>

```sql
SET bytea_output = 'escape';

SELECT 'abc \153\154\155 \052\251\124'::bytea;
     bytea
----------------
 abc klm *\251T
    
```

<div class="pgContent"><p>

    L'octet de valeur décimale 92 (antislash) est doublé en sortie. Les
    détails sont dans le <a class="xref" href="datatype-binary.html#DATATYPE-BINARY-RESESC" title="Tableau 8.8. Octets échappés en sortie pour bytea">Tableau 8.8</a>.
   </p><div class="table" id="DATATYPE-BINARY-RESESC"><p class="title"><strong>Tableau 8.8. Octets échappés en sortie pour <code class="type">bytea</code></strong></p><div class="table-contents"><table class="table" summary="Octets échappés en sortie pour bytea" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /><col class="col4" /><col class="col5" /></colgroup><thead><tr><th>Valeur décimale de l'octet</th><th>Description</th><th>Représentation de sortie échappée</th><th>Exemple</th><th>Résultat en sortie</th></tr></thead><tbody><tr><td>92</td><td>antislash</td><td><code class="literal">\\</code></td><td><code class="literal">'\134'::bytea;</code></td><td><code class="literal">\\</code></td></tr><tr><td>0 à 31 et 127 à 255</td><td>octets<span class="quote">« <span class="quote">non affichables</span> »</span></td><td><code class="literal">\<em class="replaceable"><code>xxx</code></em></code> (valeur octale)</td><td><code class="literal">'\001'::bytea;</code></td><td><code class="literal">\001</code></td></tr><tr><td>32 à 126</td><td>octets <span class="quote">« <span class="quote">affichables</span> »</span></td><td>Représentation dans le jeu de caractères du client</td><td><code class="literal">'\176'::bytea;</code></td><td><code class="literal">~</code></td></tr></tbody></table></div></div><br class="table-break" /><p>
    En fonction de l'interface utilisée pour accéder à
    <span class="productname">PostgreSQL</span>, un travail supplémentaire
    d'échappement/de «  déséchappement  » des chaînes
    <code class="type">bytea</code> peut être
    nécessaire. Il faut également
    échapper les sauts de lignes et retours à la ligne si l'interface les
    traduit automatiquement, par exemple.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datatype-character.html" title="8.3. Types caractère"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.3. Types caractère</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-binary.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-datetime.html" title="8.5. Types date/heure">8.5. Types date/heure <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/datatype-binary.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
