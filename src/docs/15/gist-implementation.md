---
title: "68.4. Implémentation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gist.html">Index GiST</a></span> » <span class="breadcrumb-node">Implémentation</span><div class="supported-versions">Supported Versions: <a href="../16/gist-implementation.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gist-extensibility.html" title="68.3. Extensibilité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gist.html" title="Chapitre 68. Index GiST">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="gist-examples.html" title="68.5. Exemples">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">68.3. Extensibilité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 68.5. Exemples</td></tr></table></div></div>

## 68\.4\. Implémentation { id="GIST-IMPLEMENTATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="gist-implementation.html#GIST-BUFFERING-BUILD">68.4.1. Méthodes de construction d'index GiST</a></span></dt></dl></div></div>

### 68\.4\.1\. Méthodes de construction d'index GiST { id="GIST-BUFFERING-BUILD" }

<div class="pgContent"><p>
    La façon la plus simple de construire un index GiST est justement
    d'insérer toutes les entrées, une par une. Ceci tend à être lent pour les
    index volumineux parce que, si les entrées d'index sont réparties partout
    dans l'index et que l'index est suffisamment gros pour ne pas tenir en
    cache, un grand nombre d'accès disque aléatoires seront nécessaires.
    <span class="productname">PostgreSQL</span> accepte deux méthodes alternatives
    pour une construction initiale d'un indexGiST : le mode
    <em class="firstterm">sorted</em> (trié) et le mode
    <em class="firstterm">buffered</em> (tampon).
   </p><p>
    La méthode par tri est seulement disponible si chacune des classes
    d'opérateur utilisée par l'index fournit une fonction
    <code class="function">sortsupport</code>, comme décrit dans <a class="xref" href="gist-extensibility.html" title="68.3. Extensibilité">Section 68.3</a>. Si c'est le cas, cette méthode est
    généralement la meilleure, donc elle est utilisée par défaut.
   </p><p>
    La méthode par cache fonctionne en n'insérant pas les lignes directement
    et immédiatement dans l'index. Il peut réduire fortement la quantité
    d'accès disques aléatoires nécessaire pour les ensembles de données non
    triés. Pour les ensembles de données bien triés, le bénéfice est plus
    petit, voire inexistant car seul un petit nombre de blocs reçoit de
    nouvelles lignes à un instant t, et ces blocs tiennent en cache même si
    l'index complet ne le peut pas.
   </p><p>
    La méthode par cache a besoin d'appeler la fonction
    <code class="function">penalty</code> plus souvent que ne le fait la méthode
    simple, ce qui consomme des ressources CPU supplémentaires. De plus, le
    cache a besoin d'un espace disque supplémentaire allant jusqu'à la taille
    de l'index résultant. L'utilisation de tampons peut aussi influencer la
    qualité de l'index résultant, de façon positive et négative. Cette
    influence dépend de plusieurs facteurs, comme la distribution des données
    en entrée et de l'implémentation de la classe d'opérateurs.
   </p><p>
    Si le tri n'est pas possible, alors par défaut la construction d'un index
    GiST bascule sur la méthode par cache quand la taille de l'index atteint
    <a class="xref" href="runtime-config-query.html#GUC-EFFECTIVE-CACHE-SIZE">effective_cache_size</a>. L'utilisation du cache peut
    être forcée ou empêchée manuellement avec le paramètre
    <code class="literal">buffering</code> de la commande CREATE INDEX. Le comportement
    par défaut est bon dans la plupart des cas mais désactiver le cache
    pourrait accélérer un peu la construction si les données en entrée sont
    triées.
   </p></div>
