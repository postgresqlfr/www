---
title: "8.9. Types adresses réseau"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types adresses réseau</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-net-types.html">18</a> / <a href="../17/datatype-net-types.html">17</a> / <a href="../16/datatype-net-types.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="datatype-geometric.html" title="8.8. Types géométriques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.8. Types géométriques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/datatype-net-types.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-bit.html" title="8.10. Type chaîne de bits">8.10. Type chaîne de bits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.9\. Types adresses réseau { id="DATATYPE-NET-TYPES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-net-types.html#DATATYPE-INET">8.9.1. <code class="type">inet</code></a></span></dt><dt><span class="sect2"><a href="datatype-net-types.html#DATATYPE-CIDR">8.9.2. <code class="type">cidr</code></a></span></dt><dt><span class="sect2"><a href="datatype-net-types.html#DATATYPE-INET-VS-CIDR">8.9.3. <code class="type">inet</code> vs <code class="type">cidr</code></a></span></dt><dt><span class="sect2"><a href="datatype-net-types.html#DATATYPE-MACADDR">8.9.4. <code class="type">macaddr</code></a></span></dt><dt><span class="sect2"><a href="datatype-net-types.html#DATATYPE-MACADDR8">8.9.5. <code class="type">macaddr8</code></a></span></dt></dl></div><a id="id-1.5.7.17.2" class="indexterm"></a><p>
    <span class="productname">PostgreSQL</span> propose des types de données pour stocker des
    adresses IPv4, IPv6 et MAC. Ceux-ci sont décrits dans le
    <a class="xref" href="datatype-net-types.html#DATATYPE-NET-TYPES-TABLE" title="Tableau 8.21. Types d'adresses réseau">Tableau 8.21</a>.
    Il est préférable d'utiliser ces types plutôt que des types texte
    standard pour stocker les adresses réseau, car ils offrent un contrôle
    de syntaxe lors de la saisie et plusieurs opérateurs et fonctions
    spécialisés (voir la <a class="xref" href="functions-net.html" title="9.12. Fonctions et opérateurs pour les adresses réseau">Section 9.12</a>).
   </p><div class="table" id="DATATYPE-NET-TYPES-TABLE"><p class="title"><strong>Tableau 8.21. Types d'adresses réseau</strong></p><div class="table-contents"><table class="table" summary="Types d'adresses réseau" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /></colgroup><thead><tr><th>Nom</th><th>Taille de stockage</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">cidr</code></td><td>7 ou 19 octets</td><td>réseaux IPv4 et IPv6</td></tr><tr><td><code class="type">inet</code></td><td>7 ou 19 octets</td><td>hôtes et réseaux IPv4 et IPv6</td></tr><tr><td><code class="type">macaddr</code></td><td>6 octets</td><td>adresses MAC</td></tr><tr><td><code class="type">macaddr8</code></td><td>8 bytes</td><td>adresses MAC (format EUI-64)</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Lors du tri de données de types <code class="type">inet</code> ou <code class="type">cidr</code>,
    les adresses IPv4 apparaissent toujours avant les adresses IPv6,
    y compris les adresses IPv4 encapsulées, comme
    ::10.2.3.4 ou ::ffff:10.4.3.2.
   </p></div>

### 8\.9\.1\. <code class="type">inet</code> { id="DATATYPE-INET" }

<div class="pgContent"><a id="id-1.5.7.17.6.2" class="indexterm"></a><p>
     Le type <code class="type">inet</code> stocke une adresse d'hôte IPv4 ou IPv6 et,
     optionnellement, son sous-réseau, le tout dans un seul champ. Le
     sous-réseau est représenté par le nombre de bits de l'adresse hôte
     constituant l'adresse réseau (le <span class="quote">« <span class="quote">masque réseau</span> »</span>).
     Si le masque réseau est 32 et l'adresse de type IPv4,
     alors la valeur n'indique pas un sous-réseau, juste un hôte.
     En IPv6, la longueur de l'adresse est de 128 bits, si bien que
     128 bits définissent une adresse réseau unique. Pour n'accepter que des
     adresses réseau, il est préférable
     d'utiliser le type <code class="type">cidr</code> plutôt que le type <code class="type">inet</code>.
    </p><p>
      Le format de saisie pour ce type est
      <em class="replaceable"><code>adresse/y</code></em>
      où
      <em class="replaceable"><code>adresse</code></em>
      est l'adresse la plus basse du réseau en IPv4 ou en IPv6
      et <em class="replaceable"><code>y</code></em>
      est le nombre de bits du masque réseau.
      Si <em class="replaceable"><code>y</code></em>
      est omis, alors le masque vaut 32 pour IPv4 et
      128 pour IPv6, et la valeur représente un hôte unique.
      À l'affichage, la portion
      <em class="replaceable"><code>/y</code></em>
      est supprimée si le masque réseau indique un hôte unique.
    </p></div>

### 8\.9\.2\. <code class="type">cidr</code> { id="DATATYPE-CIDR" }

<div class="pgContent"><a id="id-1.5.7.17.7.2" class="indexterm"></a><p>
     Le type <code class="type">cidr</code> stocke une définition de réseau
     IPv4 ou IPv6. La saisie et l'affichage suivent les conventions
     Classless Internet Domain Routing.
     Le format de saisie d'un réseau est
     <em class="replaceable"><code>address/y</code></em> où
     <em class="replaceable"><code>address</code></em> est le réseau représenté sous forme
     d'une adresse IPv4 ou IPv6 et
     <em class="replaceable"><code>y</code></em> est le nombre de bits du masque réseau.
     Si <em class="replaceable"><code>y</code></em> est omis, il calculé en
     utilisant les règles de l'ancien système de classes d'adresses,
     à ceci près qu'il est au moins assez grand pour inclure tous
     les octets saisis. Saisir une adresse réseau
     avec des bits positionnés à droite du masque indiqué est une erreur.
    </p><p>
     <a class="xref" href="datatype-net-types.html#DATATYPE-NET-CIDR-TABLE" title="Tableau 8.22. Exemples de saisie de types cidr">Tableau 8.22</a> présente quelques exemples.
    </p><div class="table" id="DATATYPE-NET-CIDR-TABLE"><p class="title"><strong>Tableau 8.22. Exemples de saisie de types <code class="type">cidr</code></strong></p><div class="table-contents"><table class="table" summary="Exemples de saisie de types cidr" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Saisie <code class="type">cidr</code></th><th>Affichage <code class="type">cidr</code></th><th><code class="literal"><code class="function">abbrev(<code class="type">cidr</code>)</code></code></th></tr></thead><tbody><tr><td>192.168.100.128/25</td><td>192.168.100.128/25</td><td>192.168.100.128/25</td></tr><tr><td>192.168/24</td><td>192.168.0.0/24</td><td>192.168.0/24</td></tr><tr><td>192.168/25</td><td>192.168.0.0/25</td><td>192.168.0.0/25</td></tr><tr><td>192.168.1</td><td>192.168.1.0/24</td><td>192.168.1/24</td></tr><tr><td>192.168</td><td>192.168.0.0/24</td><td>192.168.0/24</td></tr><tr><td>128.1</td><td>128.1.0.0/16</td><td>128.1/16</td></tr><tr><td>128</td><td>128.0.0.0/16</td><td>128.0/16</td></tr><tr><td>128.1.2</td><td>128.1.2.0/24</td><td>128.1.2/24</td></tr><tr><td>10.1.2</td><td>10.1.2.0/24</td><td>10.1.2/24</td></tr><tr><td>10.1</td><td>10.1.0.0/16</td><td>10.1/16</td></tr><tr><td>10</td><td>10.0.0.0/8</td><td>10/8</td></tr><tr><td>10.1.2.3/32</td><td>10.1.2.3/32</td><td>10.1.2.3/32</td></tr><tr><td>2001:4f8:3:ba::/64</td><td>2001:4f8:3:ba::/64</td><td>2001:4f8:3:ba/64</td></tr><tr><td>2001:4f8:3:ba:​2e0:81ff:fe22:d1f1/128</td><td>2001:4f8:3:ba:​2e0:81ff:fe22:d1f1/128</td><td>2001:4f8:3:ba:​2e0:81ff:fe22:d1f1/128</td></tr><tr><td>::ffff:1.2.3.0/120</td><td>::ffff:1.2.3.0/120</td><td>::ffff:1.2.3/120</td></tr><tr><td>::ffff:1.2.3.0/128</td><td>::ffff:1.2.3.0/128</td><td>::ffff:1.2.3.0/128</td></tr></tbody></table></div></div><br class="table-break" /></div>

### 8\.9\.3\. <code class="type">inet</code> vs <code class="type">cidr</code> { id="DATATYPE-INET-VS-CIDR" }

<div class="pgContent"><p>
        La différence principale entre les types de données <code class="type">inet</code>
        et <code class="type">cidr</code> réside dans le fait que <code class="type">inet</code> accepte
        des valeurs avec des bits non nuls à droite du masque de réseau, alors
        que <code class="type">cidr</code> ne l'accepte pas. Par exemple,
        <code class="literal">192.168.0.1/24</code> est valide pour <code class="type">inet</code>,
        mais pas pour <code class="type">cidr</code>.
       </p><div class="tip"><h3 class="title">Astuce</h3><p>
         Les fonctions <code class="function">host</code>, <code class="function">text</code> et
         <code class="function">abbrev</code> permettent de modifier le format
         d'affichage des valeurs <code class="type">inet</code> et <code class="type">cidr</code>.
        </p></div></div>

### 8\.9\.4\. <code class="type">macaddr</code> { id="DATATYPE-MACADDR" }

<div class="pgContent"><a id="id-1.5.7.17.9.2" class="indexterm"></a><a id="id-1.5.7.17.9.3" class="indexterm"></a><p>
        Le type <code class="type">macaddr</code> stocke des adresses MAC, connues par exemple
        pour les adresses de cartes réseau Ethernet (mais les adresses MAC sont
        aussi utilisées dans d'autres cas). Les saisies sont acceptées dans les
        formats suivants :

        </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="literal">'08:00:2b:01:02:03'</code></td></tr><tr><td><code class="literal">'08-00-2b-01-02-03'</code></td></tr><tr><td><code class="literal">'08002b:010203'</code></td></tr><tr><td><code class="literal">'08002b-010203'</code></td></tr><tr><td><code class="literal">'0800-2b01-0203'</code></td></tr><tr><td><code class="literal">'08002b010203'</code></td></tr></table><p>

        Ces exemples indiquent tous la même adresse. Les majuscules et les
        minuscules sont acceptées pour les chiffres <code class="literal">a</code> à
        <code class="literal">f</code>. L'affichage se fait toujours selon le premier
        des formats ci-dessus.
       </p><p>
        Le standard IEEE 802-2001 spécifie la seconde forme affichée (avec les
        tirets) comme forme canonique pour les adresses MAC, et la première
        forme (avec les :) comme utilisé avec la notation à bits retournés, MSB
        en premier, ce qui donne l'équivalence 08-00-2b-01-02-03 =
        10:00:D4:80:40:C0.  Cette convention est largement ignorée aujourd'hui
        et n'a de sens que pour des protocoles réseau obsolètes (comme Token
        Ring).  PostgreSQL ne tient pas compte des bits retournés ; tous
        les formats acceptés utilisent l'ordre canonique LSB.
       </p><p>
        Les cinq derniers formats ne font partie d'aucun standard.
       </p></div>

### 8\.9\.5\. <code class="type">macaddr8</code> { id="DATATYPE-MACADDR8" }

<div class="pgContent"><a id="id-1.5.7.17.10.2" class="indexterm"></a><a id="id-1.5.7.17.10.3" class="indexterm"></a><p>
        Le type <code class="type">macaddr8</code> stocke des adresses MAC au format EUI-64,
        connu par exemple pour les adresses de cartes réseau Ethernet (mais
        les adresses MAC sont aussi utilisées dans d'autres cas).
        Ce type accepte à la fois des adresses MAC d'une longueur de six et huit
        octets.  Les adresses MAC fournies dans un format de six octets seront
        stockées dans un format de huit octets avec les quatrième et cinquième octets
        respectivement positionnés à FF et FE.

        Veuillez noter qu'IPv6 utilise un format modifié de EUI-64 où le septième
        bit devrait être positionné à un après la conversion depuis EUI-48.  La
        fonction <code class="function">macaddr8_set7bit</code> est fournie pour
        réaliser ce changement.

        De manière générale, n'importe quelle valeur en entrée constituée de
        paires de chiffres au format hexadécimal (dans les limites d'un octet),
        systématiquement séparées ou non d'un de ces caractères
        <code class="literal">':'</code>, <code class="literal">'-'</code> ou
        <code class="literal">'.'</code> est acceptée.  Le nombre de chiffres
        hexadécimaux doit être 16 (huit octets) ou 12 (six octets).  Les
        espaces non significatifs présents avant ou après sont ignorés.

        Voici un ensemble d'exemples de formats acceptés en entrée :

        </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="literal">'08:00:2b:01:02:03:04:05'</code></td></tr><tr><td><code class="literal">'08-00-2b-01-02-03-04-05'</code></td></tr><tr><td><code class="literal">'08002b:0102030405'</code></td></tr><tr><td><code class="literal">'08002b-0102030405'</code></td></tr><tr><td><code class="literal">'0800.2b01.0203.0405'</code></td></tr><tr><td><code class="literal">'0800-2b01-0203-0405'</code></td></tr><tr><td><code class="literal">'08002b01:02030405'</code></td></tr><tr><td><code class="literal">'08002b0102030405'</code></td></tr></table><p>

        Ces exemples spécifient tous la même adresse.  Les majuscules et les
        minuscules sont acceptées pour les caractères de
        <code class="literal">a</code> jusqu'à <code class="literal">f</code>. La sortie sera
        toujours au même format que le premier exemple.
       </p><p>
        Les six derniers formats en entrée qui sont mentionnés au-dessus ne
        font partie d'aucun standard.
       </p><p>
        Pour convertir une adresse MAC traditionnelle de 48 bits au format
        EUI-48 vers le format modifié EUI-64 pour pouvoir être incluse dans la
        partie hôte d'une adresse IPv6, utilisez
        <code class="function">macaddr8_set7bit</code> comme ceci :

        </p></div>

```sql
SELECT macaddr8_set7bit('08:00:2b:01:02:03');

    macaddr8_set7bit
-------------------------
 0a:00:2b:ff:fe:01:02:03
(1 row)

        
```

<div class="pgContent"><p>

       </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datatype-geometric.html" title="8.8. Types géométriques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.8. Types géométriques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/datatype-net-types.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-bit.html" title="8.10. Type chaîne de bits">8.10. Type chaîne de bits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/datatype-net-types.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
