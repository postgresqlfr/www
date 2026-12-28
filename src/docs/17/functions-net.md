---
title: "9.12. Fonctions et opérateurs pour les adresses réseau"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs pour les adresses réseau</span><div class="supported-versions">Supported Versions: <a href="../18/functions-net.html">18</a> / <strong>17</strong> / <a href="../16/functions-net.html">16</a> / <a href="../15/functions-net.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-geometry.html" title="9.11. Fonctions et opérateurs de géométrie"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.11. Fonctions et opérateurs de géométrie</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-net.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">9.13. Fonctions et opérateurs de recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.12\. Fonctions et opérateurs pour les adresses réseau { id="FUNCTIONS-NET" }

<div class="pgContent"><p>
  Les types pour les adresses réseau IP, <code class="type">cidr</code> et
  <code class="type">inet</code>, supportent les opérateurs de comparaison habituels
  indiqués dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> ainsi que les
  opérateurs et fonctions spécialisés indiqués dans <a class="xref" href="functions-net.html#CIDR-INET-OPERATORS-TABLE" title="Tableau 9.39. Opérateurs d'adresse IP">Tableau 9.39</a> et <a class="xref" href="functions-net.html#CIDR-INET-FUNCTIONS-TABLE" title="Tableau 9.40. Fonctions des adresses IP">Tableau 9.40</a>.
 </p><p>
  Toute valeur <code class="type">cidr</code> peut être convertie implicitement en
  <code class="type">inet</code> ; de ce fait, les opérateurs et fonctions indiqués
  ici comme travaillant sur des valeurs <code class="type">inet</code> fonctionnent aussi
  sur des valeurs <code class="type">cidr</code>. (Quand il y a des fonctions séparées
  pour <code class="type">inet</code> et <code class="type">cidr</code>, c'est dû au comportement
  différent pour les deux cas.) De plus, il est permis de convertir une
  valeur <code class="type">inet</code> en une valeur <code class="type">cidr</code>. Quand cela se
  fait, tout bit à droite du masque réseau est mis à zéro silencieusement
  pour créer une valeur <code class="type">cidr</code> valide.
 </p><div class="table" id="CIDR-INET-OPERATORS-TABLE"><p class="title"><strong>Tableau 9.39. Opérateurs d'adresse IP</strong></p><div class="table-contents"><table class="table" summary="Opérateurs d'adresse IP" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Opérateur
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">&lt;&lt;</code> <code class="type">inet</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Le sous-réseau est-il strictement contenu dans l'autre
       sous-réseau ? Cet opérateur, et les quatre suivants, testent
       l'inclusion du sous-réseau. Ils considèrent seulement les parties
       réseau des deux adresses (ignorant tout bit à droite des masques
       réseau), et déterminent si un réseau est identique ou un sous-réseau
       de l'autre.
      </p>
      <p>
       <code class="literal">inet '192.168.1.5' &lt;&lt; inet '192.168.1/24'</code>
       → <code class="returnvalue">t</code>
      </p>
      <p>
       <code class="literal">inet '192.168.0.5' &lt;&lt; inet '192.168.1/24'</code>
       → <code class="returnvalue">f</code>
      </p>
      <p>
       <code class="literal">inet '192.168.1/24' &lt;&lt; inet '192.168.1/24'</code>
       → <code class="returnvalue">f</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">&lt;&lt;=</code> <code class="type">inet</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le sous-réseau est contenu dans ou égal au sous-réseau ?
      </p>
      <p>
       <code class="literal">inet '192.168.1/24' &lt;&lt;= inet '192.168.1/24'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">&gt;&gt;</code> <code class="type">inet</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que ce sous-réseau est contenu strictement dans le sous-réseau ?
      </p>
      <p>
       <code class="literal">inet '192.168.1/24' &gt;&gt; inet '192.168.1.5'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">&gt;&gt;=</code> <code class="type">inet</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce que le sous-réseau contient ou est égal au sous-réseau ?
      </p>
      <p>
       <code class="literal">inet '192.168.1/24' &gt;&gt;= inet '192.168.1/24'</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">&amp;&amp;</code> <code class="type">inet</code>
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Est-ce qu'un des sous-réseaux contient ou est égale à l'autre ?
      </p>
      <p>
       <code class="literal">inet '192.168.1/24' &amp;&amp; inet '192.168.1.80/28'</code>
       → <code class="returnvalue">t</code>
      </p>
      <p>
       <code class="literal">inet '192.168.1/24' &amp;&amp; inet '192.168.2.0/28'</code>
       → <code class="returnvalue">f</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="literal">~</code> <code class="type">inet</code>
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Calcule un NOT bit à bit.
      </p>
      <p>
       <code class="literal">~ inet '192.168.1.6'</code>
       → <code class="returnvalue">63.87.254.249</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">&amp;</code> <code class="type">inet</code>
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Calcule un AND bit à bit.
      </p>
      <p>
       <code class="literal">inet '192.168.1.6' &amp; inet '0.0.0.255'</code>
       → <code class="returnvalue">0.0.0.6</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">|</code> <code class="type">inet</code>
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Calcule un OR bit à bit.
      </p>
      <p>
       <code class="literal">inet '192.168.1.6' | inet '0.0.0.255'</code>
       → <code class="returnvalue">192.168.1.255</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">+</code> <code class="type">bigint</code>
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Ajoute un décalage à une adresse.
      </p>
      <p>
       <code class="literal">inet '192.168.1.6' + 25</code>
       → <code class="returnvalue">192.168.1.31</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">bigint</code> <code class="literal">+</code> <code class="type">inet</code>
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Ajoute un décalage à une adresse.
      </p>
      <p>
       <code class="literal">200 + inet '::ffff:fff0:1'</code>
       → <code class="returnvalue">::ffff:255.240.0.201</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">-</code> <code class="type">bigint</code>
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Soustrait un décalage à une adresse.
      </p>
      <p>
       <code class="literal">inet '192.168.1.43' - 36</code>
       → <code class="returnvalue">192.168.1.7</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="type">inet</code> <code class="literal">-</code> <code class="type">inet</code>
       → <code class="returnvalue">bigint</code>
      </p>
      <p>
       Calcule la différence de deux adresses.
      </p>
      <p>
       <code class="literal">inet '192.168.1.43' - inet '192.168.1.19'</code>
       → <code class="returnvalue">24</code>
      </p>
      <p>
       <code class="literal">inet '::1' - inet '::ffff:1'</code>
       → <code class="returnvalue">-4294901760</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="table" id="CIDR-INET-FUNCTIONS-TABLE"><p class="title"><strong>Tableau 9.40. Fonctions des adresses IP</strong></p><div class="table-contents"><table class="table" summary="Fonctions des adresses IP" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">abbrev</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Crée un format d'affichage abrévié sous la forme d'un texte. (Le
       résultat est le même que ce que produit la fonction de sortie du type
       <code class="type">inet</code> ; c'est <span class="quote">« <span class="quote">abrévié</span> »</span> seulement en
       comparaison du résultat d'une conversion explicite vers du
       <code class="type">text</code> qui, pour des raisons historiques, ne supprimera
       jamais la partie du masque réseau.)
      </p>
      <p>
       <code class="literal">abbrev(inet '10.1.0.0/32')</code>
       → <code class="returnvalue">10.1.0.0</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">abbrev</code> ( <code class="type">cidr</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Crée un format d'affichage abrévié sous la forme d'un texte.
       (L'abréviation consiste en la suppression des octets zéro à droite du
       masque réseau ; il y a plus d'exemples dans <a class="xref" href="datatype-net-types.html#DATATYPE-NET-CIDR-TABLE" title="Tableau 8.22. Exemples de saisie de types cidr">Tableau 8.22</a>.)
      </p>
      <p>
       <code class="literal">abbrev(cidr '10.1.0.0/16')</code>
       → <code class="returnvalue">10.1/16</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.3.1.1.1" class="indexterm"></a>
       <code class="function">broadcast</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Calcule l'adresse de broadcast pour le réseau de l'adresse.
      </p>
      <p>
       <code class="literal">broadcast(inet '192.168.1.5/24')</code>
       → <code class="returnvalue">192.168.1.255/24</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.4.1.1.1" class="indexterm"></a>
       <code class="function">family</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie la famille de l'adresse : <code class="literal">4</code> pour IPv4,
       <code class="literal">6</code> pour IPv6.
      </p>
      <p>
       <code class="literal">family(inet '::1')</code>
       → <code class="returnvalue">6</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">host</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie l'adresse IP sous forme de texte, en ignorant le masque réseau.
      </p>
      <p>
       <code class="literal">host(inet '192.168.1.0/24')</code>
       → <code class="returnvalue">192.168.1.0</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.6.1.1.1" class="indexterm"></a>
       <code class="function">hostmask</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Calcule le masque de l'hôte pour le réseau de l'adresse.
      </p>
      <p>
       <code class="literal">hostmask(inet '192.168.23.20/30')</code>
       → <code class="returnvalue">0.0.0.3</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.7.1.1.1" class="indexterm"></a>
       <code class="function">inet_merge</code> ( <code class="type">inet</code>, <code class="type">inet</code> )
       → <code class="returnvalue">cidr</code>
      </p>
      <p>
       Calcule le plus petit réseau qui inclut les deux réseaux donnés.
      </p>
      <p>
       <code class="literal">inet_merge(inet '192.168.1.5/24', inet '192.168.2.5/24')</code>
       → <code class="returnvalue">192.168.0.0/22</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.8.1.1.1" class="indexterm"></a>
       <code class="function">inet_same_family</code> ( <code class="type">inet</code>, <code class="type">inet</code> )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Teste si les adresses appartiennent à la même famille IP.
      </p>
      <p>
       <code class="literal">inet_same_family(inet '192.168.1.5/24', inet '::1')</code>
       → <code class="returnvalue">f</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.9.1.1.1" class="indexterm"></a>
       <code class="function">masklen</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie la longueur du masque réseau en bits.
      </p>
      <p>
       <code class="literal">masklen(inet '192.168.1.5/24')</code>
       → <code class="returnvalue">24</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.10.1.1.1" class="indexterm"></a>
       <code class="function">netmask</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Calcule le masque réseau pour le réseau de l'adresse.
      </p>
      <p>
       <code class="literal">netmask(inet '192.168.1.5/24')</code>
       → <code class="returnvalue">255.255.255.0</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.11.1.1.1" class="indexterm"></a>
       <code class="function">network</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">cidr</code>
      </p>
      <p>
       Renvoie la partie réseau de l'adresse, mettant à zéro tout ce qui se
       trouve à droit du masque réseau. (Ceci est équivalent à convertir la
       valeur en <code class="type">cidr</code>.)
      </p>
      <p>
       <code class="literal">network(inet '192.168.1.5/24')</code>
       → <code class="returnvalue">192.168.1.0/24</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.12.1.1.1" class="indexterm"></a>
       <code class="function">set_masklen</code> ( <code class="type">inet</code>, <code class="type">integer</code> )
       → <code class="returnvalue">inet</code>
      </p>
      <p>
       Configure la longueur du masque réseau pour une valeur
       <code class="type">inet</code>. La partie adresse ne change pas.
      </p>
      <p>
       <code class="literal">set_masklen(inet '192.168.1.5/24', 16)</code>
       → <code class="returnvalue">192.168.1.5/16</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">set_masklen</code> ( <code class="type">cidr</code>, <code class="type">integer</code> )
       → <code class="returnvalue">cidr</code>
      </p>
      <p>
       Configure la longueur du masque réseau pour une valeur
       <code class="type">cidr</code>. Les bits d'adresse à droit du nouveau masque réseau
       sont configurés à zéro.
      </p>
      <p>
       <code class="literal">set_masklen(cidr '192.168.1.0/24', 16)</code>
       → <code class="returnvalue">192.168.0.0/16</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.5.2.2.14.1.1.1" class="indexterm"></a>
       <code class="function">text</code> ( <code class="type">inet</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie l'adresse IP non abrévié et la longueur du masque réseau en
       texte. (Ceci a le même résultat qu'une conversion explicite vers
       <code class="type">text</code>.)
      </p>
      <p>
       <code class="literal">text(inet '192.168.1.5')</code>
       → <code class="returnvalue">192.168.1.5/32</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="tip"><h3 class="title">Astuce</h3><p>
   Les fonctions <code class="function">abbrev</code>, <code class="function">host</code> et
   <code class="function">text</code> ont pour but principal d'offrir des formats
   d'affichage alternatifs pour les adresses IP.
  </p></div><p>
  Les types d'adresse MAC, <code class="type">macaddr</code> et <code class="type">macaddr8</code>,
  supportent les opérateurs de comparaison habituels indiqués dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> ainsi que les fonctions
  spécialisées indiquées dans <a class="xref" href="functions-net.html#MACADDR-FUNCTIONS-TABLE" title="Tableau 9.41. Fonctions pour les adresses MAC">Tableau 9.41</a>. De
  plus, ils supportent les opérateurs logiques bit à bit
  <code class="literal">~</code>, <code class="literal">&amp;</code> et <code class="literal">|</code>
  (NOT, AND et OR), comme indiqué ci-dessus pour les adresses IP.
 </p><div class="table" id="MACADDR-FUNCTIONS-TABLE"><p class="title"><strong>Tableau 9.41. Fonctions pour les adresses MAC</strong></p><div class="table-contents"><table class="table" summary="Fonctions pour les adresses MAC" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.8.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">trunc</code> ( <code class="type">macaddr</code> )
       → <code class="returnvalue">macaddr</code>
      </p>
      <p>
       Configure les trois derniers octets de l'adresse à zéro. Le préfixe
       restant peut être associé avec un manufacturier particulier (en
       utilisant les données non inclus dans
       <span class="productname">PostgreSQL</span>).
      </p>
      <p>
       <code class="literal">trunc(macaddr '12:34:56:78:90:ab')</code>
       → <code class="returnvalue">12:34:56:00:00:00</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">trunc</code> ( <code class="type">macaddr8</code> )
       → <code class="returnvalue">macaddr8</code>
      </p>
      <p>
       Configure les 5 derniers octets de l'adresse à zéro. Le préfixe
       restant peut être associé à un manufacturier particulier (en utilisant
       des données non inclus dans <span class="productname">PostgreSQL</span>).
      </p>
      <p>
       <code class="literal">trunc(macaddr8 '12:34:56:78:90:ab:cd:ef')</code>
       → <code class="returnvalue">12:34:56:00:00:00:00:00</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.18.8.2.2.3.1.1.1" class="indexterm"></a>
       <code class="function">macaddr8_set7bit</code> ( <code class="type">macaddr8</code> )
       → <code class="returnvalue">macaddr8</code>
      </p>
      <p>
       Configure le 7è bit de l'adresse à un, créant ce qui est connu comme
       un EUI-64 modifié, pour inclusion dans une adresse IPv6.
      </p>
      <p>
       <code class="literal">macaddr8_set7bit(macaddr8 '00:34:56:ab:cd:ef')</code>
       → <code class="returnvalue">02:34:56:ff:fe:ab:cd:ef</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-geometry.html" title="9.11. Fonctions et opérateurs de géométrie"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.11. Fonctions et opérateurs de géométrie</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/functions-net.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">9.13. Fonctions et opérateurs de recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/functions-net.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-net.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
