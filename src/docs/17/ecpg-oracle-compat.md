---
title: "34.16. Mode de compatibilité Oracle"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Mode de compatibilité <span class="productname">Oracle</span></span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-oracle-compat.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-oracle-compat.html">16</a> / <a href="../15/ecpg-oracle-compat.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-informix-compat.html" title="34.15. Mode de Compatibilité Informix">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 34. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-develop.html" title="34.17. Fonctionnement Interne">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.15. Mode de Compatibilité <span class="productname">Informix</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.17. Fonctionnement Interne</td></tr></table></div></div>

## 34\.16\. Mode de compatibilité <span class="productname">Oracle</span> { id="ECPG-ORACLE-COMPAT" }

<div class="pgContent"><p>
  <code class="command">ecpg</code> peut être exécuté dans un <em class="firstterm">mode de
  compatibilité Oracle</em>. Si ce mode est actif, il essaie de se
  comporter comme si c'était du <span class="productname">Pro*C</span> Oracle.
 </p><p>
  En fait, ce mode change le comportement d'<code class="command">ecpg</code> de trois
  façons :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Remplit les tableaux de caractères recevant des types chaîne de caractères
     avec des espaces à la fin pour obtenir la longueur indiquée
    </p></li><li class="listitem"><p>
     Un octet zéro termine ces tableaux de caractères, et configure la variable
     indicateur si la troncature survient
    </p></li><li class="listitem"><p>
     Configure l'indicateur null à <code class="literal">-1</code> quand les tableaux de
     caractères reçoivent des types de chaînes de caractères vides
    </p></li></ul></div><p>
 </p></div>
