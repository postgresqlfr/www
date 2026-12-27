---
title: "35.1. Introduction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="largeobjects.html">Large Objects</a></span> » <span class="breadcrumb-node">Introduction</span><div class="supported-versions">Supported Versions: <a href="../18/lo-intro.html">18</a> / <a href="../17/lo-intro.html">17</a> / <strong>16</strong> / <a href="../15/lo-intro.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="largeobjects.html" title="Chapitre 35. Large Objects">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="largeobjects.html" title="Chapitre 35. Large Objects">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="lo-implementation.html" title="35.2. Fonctionnalités de l'implantation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 35. Large Objects </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.2. Fonctionnalités de l'implantation</td></tr></table></div></div>

## 35\.1\. Introduction { id="LO-INTRO" }

<div class="pgContent"><a id="id-1.7.4.6.2" class="indexterm"></a><p>
   Tous les « Large Objects » sont enregistrés dans un seul catalogue système
   nommé <a class="link" href="catalog-pg-largeobject.html" title="53.30. pg_largeobject"><code class="structname">pg_largeobject</code></a>.
   Chaque « Large Object » a aussi une entrée dans la table système
   <a class="link" href="catalog-pg-largeobject-metadata.html" title="53.31. pg_largeobject_metadata"><code class="structname">pg_largeobject_metadata</code></a>.
   Les « Large Objects » peuvent être créés, modifiés et supprimés en
   utilisant une API de lecture/écriture très similaire à celle des
   opérations standards sur les fichiers.
  </p><p>
   <span class="productname">PostgreSQL</span> accepte aussi un système de stockage
   appelé <a class="link" href="storage-toast.html" title="73.2. TOAST"><span class="quote">« <span class="quote"><acronym class="acronym">TOAST</acronym></span> »</span></a> qui
   stocke automatiquement les valeurs ne tenant pas sur un bloc de la base de
   données dans une aire de stockage secondaire par table. Ceci rend
   partiellement obsolète la fonctionnalité des « Large Objects ». Un
   avantage restant des « Large Objects » est qu'il autorise les valeurs de
   plus de 4 To en taille alors que les champs <acronym class="acronym">TOAST</acronym>
   peuvent être d'au plus 1 Go. De plus, lire et mettre à jour des
   portions d'un « Large Object » se fait très simplement en
   conservant de bonnes performances alors que la plupart des opérations sur
   un champ mis dans la partie <acronym class="acronym">TOAST</acronym> demandera une lecture
   ou une écriture de la valeur totale.
  </p></div>
