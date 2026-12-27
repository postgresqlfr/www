---
title: "H.1. Interfaces client"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="external-projects.html">Projets externes</a></span> » <span class="breadcrumb-node">Interfaces client</span><div class="supported-versions">Supported Versions: <a href="../18/external-interfaces.html">18</a> / <a href="../17/external-interfaces.html">17</a> / <a href="../16/external-interfaces.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="external-projects.html" title="Annexe H. Projets externes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="external-projects.html" title="Annexe H. Projets externes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="external-admin-tools.html" title="H.2. Outils d'administration">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe H. Projets externes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> H.2. Outils d'administration</td></tr></table></div></div>

## H\.1\. Interfaces client { id="EXTERNAL-INTERFACES" }

<div class="pgContent"><a id="id-1.11.9.3.2" class="indexterm"></a><p>
   Il n'existe que deux interfaces clients dans la distribution
   de base de <span class="productname">PostgreSQL</span> :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a class="link" href="libpq.html" title="Chapitre 34. libpq -- Bibliothèque C">libpq</a>, car il s'agit de
      l'interface principale pour le langage C et parce que de nombreuses
      interfaces clients sont construites par dessus ;
     </p></li><li class="listitem"><p>
      <a class="link" href="ecpg.html" title="Chapitre 36. ECPG -- SQL embarqué en C">ECPG</a>, car il dépend de la grammaire
      SQL côté serveur et est donc sensible aux modifications internes de
      <span class="productname">PostgreSQL</span>.
     </p></li></ul></div><p>

   Toutes les autres interfaces sont des projets externes et sont distribuées
   séparément. Une <a class="ulink" href="https://wiki.postgresql.org/wiki/List_of_drivers" target="_top">liste des
   interfaces</a> est maintenue dans le wiki PostgreSQL.
   Certains de ces projets peuvent ne pas être distribués sous la même
   licence que <span class="productname">PostgreSQL</span>.
   Pour obtenir plus d'informations sur chaque interface, avec les termes de la
   licence, référez-vous au site web et à la documentation.
  </p><p>
    <a class="ulink" href="https://wiki.postgresql.org/wiki/List_of_drivers" target="_top">https://wiki.postgresql.org/wiki/List_of_drivers</a>
  </p></div>
