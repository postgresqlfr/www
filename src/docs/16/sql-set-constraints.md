<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SET CONSTRAINTS</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-set.html" title="SET" /><link rel="next" href="sql-set-role.html" title="SET ROLE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET CONSTRAINTS</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-set.html" title="SET">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-set-role.html" title="SET ROLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SET ROLE</td></tr></table></div><div class="refentry" id="SQL-SET-CONSTRAINTS"><div class="titlepage"></div><a id="id-1.9.3.175.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle" id="SQL-SET-CONSTRAINTS-TITLE">SET CONSTRAINTS</span></h2><p>SET CONSTRAINTS — initialise le moment de vérification de contrainte de la transaction en
   cours</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">SET CONSTRAINTS { ALL | <em class="replaceable"><code>nom</code></em> [, ...] } { DEFERRED | IMMEDIATE }
  </pre></div><div class="refsect1" id="id-1.9.3.175.5"><h2>Description</h2><p>
   <code class="command">SET CONSTRAINTS</code> initialise le comportement de la
   vérification des contraintes dans la transaction en cours.
   Les contraintes <code class="literal">IMMEDIATE</code> sont vérifiées à la fin de
   chaque instruction. Les contraintes <code class="literal">DEFERRED</code> ne sont
   vérifiées qu'à la validation de la transaction. Chaque contrainte a son
   propre mode <code class="literal">IMMEDIATE</code> ou <code class="literal">DEFERRED</code>.
  </p><p>
   À la création, une contrainte se voit donner une des trois
   caractéristiques : <code class="literal">DEFERRABLE INITIALLY DEFERRED</code>,
   <code class="literal">DEFERRABLE INITIALLY IMMEDIATE</code> ou
   <code class="literal">NOT DEFERRABLE</code>. La troisième forme est toujours
   <code class="literal">IMMEDIATE</code> et n'est pas affectée par la commande
   <code class="command">SET CONSTRAINTS</code>. Les deux premières classes commencent
   chaque transaction dans le mode indiqué mais leur comportement peut changer à
   l'intérieur d'une transaction par <code class="command">SET CONSTRAINTS</code>.
  </p><p>
   <code class="command">SET CONSTRAINTS</code> avec une liste de noms de contraintes
   modifie le mode de ces contraintes (qui doivent toutes être différables).
   Chaque nom de contrainte peut être qualifié d'un schéma.
   Le chemin de recherche des schémas est utilisé pour trouver le premier
   nom correspondant si aucun nom de schéma n'a été indiqué.
   <code class="command">SET CONSTRAINTS ALL</code> modifie le mode de toutes les
   contraintes déférables.
  </p><p>
   Lorsque <code class="command">SET CONSTRAINTS</code> modifie le mode d'une contrainte
   de <code class="literal">DEFERRED</code> à <code class="literal">IMMEDIATE</code>, le nouveau
   mode prend effet rétroactivement : toute modification de données qui
   aurait été vérifiée à la fin de la transaction est en fait vérifiée lors de
   l'exécution de la commande <code class="command">SET CONSTRAINTS</code>. Si une
   contrainte est violée, la commande <code class="command">SET CONSTRAINTS</code> échoue
   (et ne change pas le mode de contrainte). Du coup, <code class="command">SET
    CONSTRAINTS</code> peut être utilisée pour forcer la vérification de
   contraintes à un point spécifique d'une transaction.
  </p><p>
   Actuellement, seules les contraintes <code class="literal">UNIQUE</code>,
   <code class="literal">PRIMARY KEY</code>, <code class="literal">REFERENCES</code> (clé
   étrangère) et <code class="literal">EXCLUDE</code> sont affectées par ce paramètre.
   Les contraintes <code class="literal">NOT NULL</code> et <code class="literal">CHECK</code>
   sont toujours vérifiées immédiatement quand une ligne est insérée ou
   modifiée (<span class="emphasis"><em>pas</em></span> à la fin de l'instruction). Les
   contraintes uniques et d'exclusion qui n'ont pas été déclarées
   <code class="literal">DEFERRABLE</code> sont aussi vérifiées immédiatement.
  </p><p>
   Le déclenchement des triggers qui sont déclarés comme des <span class="quote">« <span class="quote">triggers
    de contraintes</span> »</span> est aussi contrôlé par ce paramètre  --  ils se
   déclenchent au même moment que la contrainte associée devait être vérifiée.
  </p></div><div class="refsect1" id="id-1.9.3.175.6"><h2>Notes</h2><p>
   Comme <span class="productname">PostgreSQL</span> ne nécessite pas les noms de
   contraintes d'être uniques à l'intérieur d'un schéma (mais seulement par
   tables), il est possible qu'il y ait plus d'une correspondance pour un
   nom de contrainte spécifié. Dans ce cas, <code class="command">SET CONSTRAINTS</code>
   agira sur toutes les correspondances. Pour un nom sans qualification de
   schéma, une fois qu'une ou plusieurs correspondances ont été trouvées dans
   les schémas du chemin de recherche, les autres schémas du chemin ne sont pas
   testés.
  </p><p>
   Cette commande altère seulement le comportement des contraintes à l'intérieur
   de la transaction en cours. Exécuter cette commande en dehors d'un bloc de
   transaction cause l'émission d'un message d'avertissement mais n'a pas
   d'autres effets.
  </p></div><div class="refsect1" id="id-1.9.3.175.7"><h2>Compatibilité</h2><p>
   Cette commande est compatible avec le comportement défini par le standard
   SQL en dehors du fait que, dans <span class="productname">PostgreSQL</span>, il
   ne s'applique pas aux contraintes <code class="literal">NOT NULL</code> et
   <code class="literal">CHECK</code>. De plus, <span class="productname">PostgreSQL</span>
   vérifie les contraintes uniques non déferrables immédiatement, pas à la
   fin de l'instruction comme le standard le suggère.
  </p></div></div></div></body></html>