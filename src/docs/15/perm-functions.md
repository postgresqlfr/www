---
title: "22.6. Sécurité des fonctions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Sécurité des fonctions</span><div class="supported-versions">Supported Versions: <a href="../18/perm-functions.html">18</a> / <a href="../17/perm-functions.html">17</a> / <a href="../16/perm-functions.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="predefined-roles.html" title="22.5. Rôles prédéfinis">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">22.5. Rôles prédéfinis </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 23. Administration des bases de données</td></tr></table></div></div>

## 22\.6\. Sécurité des fonctions { id="PERM-FUNCTIONS" }

<div class="pgContent"><p>
   Les fonctions, les triggers et les politiques de sécurité au niveau ligne
   autorisent à l'intérieur du serveur les utilisateurs à insérer du code que
   d'autres utilisateurs peuvent exécuter sans en avoir l'intention. Par
   conséquent, ces mécanismes permettent aux utilisateurs d'utiliser un
   <span class="quote">« <span class="quote">cheval de Troie</span> »</span> contre d'autres utilisateurs avec une
   relative facilité. La protection la plus forte est un contrôle strict sur
   qui peut définir des objets. Quand cela n'est pas possible, écrivez les
   requêtes en se référant seulement aux objets dont les propriétaires sont
   dignes de confiance. Supprimez de
   <code class="varname">search_path</code> tout schéma permettant à des
   utilisateurs non dignes de confiance de créer des objets.
  </p><p>
   Les fonctions sont exécutées à l'intérieur du processus serveur avec les
   droits au niveau système d'exploitation du démon serveur de la base de
   données. Si le langage de programmation utilisé par la fonction autorise les
   accès mémoire non contrôlés, il est possible de modifier les structures de
   données internes du serveur. Du coup, parmi d'autres choses, de telles
   fonctions peuvent dépasser les contrôles d'accès au système. Les langages de
   fonctions qui permettent un tel accès sont considérées <span class="quote">« <span class="quote">sans
    confiance</span> »</span> et <span class="productname">PostgreSQL</span> autorise uniquement les
   superutilisateurs à écrire des fonctions dans ces langages.
  </p></div>
