<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>22.4. Supprimer des rôles</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="role-membership.html" title="22.3. Appartenance d'un rôle" /><link rel="next" href="predefined-roles.html" title="22.5. Rôles prédéfinis" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Supprimer des rôles</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="role-membership.html" title="22.3. Appartenance d'un rôle">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="predefined-roles.html" title="22.5. Rôles prédéfinis">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">22.3. Appartenance d'un rôle </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 22.5. Rôles prédéfinis</td></tr></table></div><div class="sect1" id="ROLE-REMOVAL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">22.4. Supprimer des rôles <a href="#ROLE-REMOVAL" class="id_link">#</a></h2></div></div></div><p>
   Comme les rôles peuvent posséder des objets dans une base de données et
   peuvent détenir des droits pour accéder à d'autres objets, supprimer un
   rôle n'est généralement pas la seule exécution d'un
   <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP ROLE</code></a>. Tout
   objet appartenant à un rôle doit d'abord être
   supprimé ou réaffecté à d'autres propriétaires ; et tout droit donné à
   un rôle doit être révoqué.
  </p><p>
   L'appartenance des objets doit être transférée, un à la fois, en utilisant
   des commandes <code class="command">ALTER</code>, par exemple :
</p><pre class="programlisting">
ALTER TABLE table_de_bob OWNER TO alice;
   </pre><p>
   Il est aussi possible d'utiliser la commande
   <a class="link" href="sql-reassign-owned.html" title="REASSIGN OWNED"><code class="command">REASSIGN OWNED</code></a>
   pour réaffecter tous les objets du rôle à
   supprimer à un autre rôle. Comme <code class="command">REASSIGN OWNED</code> ne peut
   pas accéder aux objets dans les autres bases, il est nécessaire de l'exécuter
   dans chaque base qui contient des objets possédés par le rôle. (Notez que la
   première exécution de <code class="command">REASSIGN OWNED</code> changera le
   propriétaire de tous les objets partagés entre bases de données, donc les
   bases et les tablespaces, qui appartiennent au rôle à supprimer.)
  </p><p>
   Une fois que tous les objets importants ont été transférés aux nouveaux
   propriétaires, tout objet restant possédé par le rôle à supprimer peut
   être supprimé avec la commande
   <a class="link" href="sql-drop-owned.html" title="DROP OWNED"><code class="command">DROP OWNED</code></a>. Encore
   une fois, cette commande ne peut pas accéder aux objets des autres bases
   de données, donc il est nécessaire de l'exécuter sur chaque base qui
   contient des objets dont le propriétaire correspond au rôle à supprimer.
   De plus, <code class="command">DROP OWNED</code> ne supprimera pas des bases ou
   tablespaces entiers, donc il est nécessaire de le faire manuellement si
   le rôle possède des bases et/ou des tablespaces qui n'auraient pas été
   transférés à d'autres rôles.
  </p><p>
   <code class="command">DROP OWNED</code> fait aussi attention à supprimer tout droit
   donné au rôle cible pour les objets qui ne lui appartiennent pas. Comme
   <code class="command">REASSIGN OWNED</code> ne touche pas à ces objets, il est
   souvent nécessaire d'exécuter à la fois <code class="command">REASSIGN OWNED</code>
   et <code class="command">DROP OWNED</code> (dans cet ordre !) pour supprimer
   complètement les dépendances d'un rôle à supprimer.
  </p><p>
   En bref, les actions de suppression d'un rôle propriétaire d'objets
   sont :
  </p><pre class="programlisting">
REASSIGN OWNED BY role_a_supprimer TO role_remplacant;
DROP OWNED BY role_a_supprimer;
-- répétez les commandes ci-dessus pour chaque base de données de l'instance
DROP ROLE role_a_supprimer;
  </pre><p>
   Lorsque les objets ne sont pas tous transférés au même rôle, il est
   préférable de gérer les exceptions manuellement, puis de réaliser les étapes
   ci-dessus pour le reste.
  </p><p>
   Si <code class="command">DROP ROLE</code> est tenté alors que des objets dépendants
   sont toujours présents, il enverra des messages identifiant les objets à
   réaffecter ou supprimer.
  </p></div></div></body></html>