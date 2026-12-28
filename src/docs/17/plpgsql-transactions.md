---
title: "41.8. Gestion des transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Gestion des transactions</span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-transactions.html">18</a> / <strong>17</strong> / <a href="../16/plpgsql-transactions.html">16</a> / <a href="../15/plpgsql-transactions.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql-cursors.html" title="41.7. Curseurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.7. Curseurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-transactions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-errors-and-messages.html" title="41.9. Erreurs et messages">41.9. Erreurs et messages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 41\.8\. Gestion des transactions { id="PLPGSQL-TRANSACTIONS" }

<div class="pgContent"><a id="id-1.8.8.10.2" class="indexterm"></a><p id="PLPGSQL-TRANSACTION-CHAIN">
   Une nouvelle transaction démarre avec les caractéristiques de transaction
   avec leurs valeurs par défaut, comme le niveau d'isolation.
   Dans le cas où les transactions sont validées à l'intérieur d'une
   boucle, on peut désirer qu'une transaction démarre automatiquement
   avec les mêmes caractéristiques que la précédente. Les commandes
   <code class="command">COMMIT AND CHAIN</code> et <code class="command">ROLLBACK AND
    CHAIN</code> font cela.
  </p><p>
   Dans les procédures appelées par la commande <code class="command">CALL</code> ainsi
   que dans les blocs de code anonymes (commande <code class="command">DO</code>), il
   est possible de terminer les transactions en utilisant les commandes
   <code class="command">COMMIT</code> et <code class="command">ROLLBACK</code>. Une nouvelle
   transaction est démarrée automatiquement après qu'une transaction ait été
   terminée en utilisant ces commandes, donc il n'existe pas de commande
   <code class="command">START TRANSACTION</code>. (Notez que <code class="command">BEGIN</code>
   et <code class="command">END</code> ont une signification différente dans PL/pgSQL.)
  </p><p>
   Voici un exemple simple :
   </p></div>

```sql
CREATE PROCEDURE transaction_test1()
LANGUAGE plpgsql
AS $$
BEGIN
    FOR i IN 0..9 LOOP
        INSERT INTO test1 (a) VALUES (i);
        IF i % 2 = 0 THEN
            COMMIT;
        ELSE
            ROLLBACK;
        END IF;
    END LOOP;
END
$$;

CALL transaction_test1();
   
```

<div class="pgContent"><p>
  </p><p>
   Le contrôle des transactions est seulement possible dans les appels à
   <code class="command">CALL</code> et <code class="command">DO</code> à partir du plus haut
   niveau ou dans les appels imbriqués à <code class="command">CALL</code> ou
   <code class="command">DO</code> sans autre commande. Par exemple, si la pile d'appel
   est <code class="command">CALL proc1()</code> → <code class="command">CALL proc2()</code>
   → <code class="command">CALL proc3()</code>, alors la deuxième et la troisième
   procédures peuvent exécuter les actions de contrôle de transaction. Mais
   si la pile d'appel est <code class="command">CALL proc1()</code> →
   <code class="command">SELECT func2()</code> → <code class="command">CALL proc3()</code>,
   alors la dernière procédure ne peut pas faire de contrôle de transactions
   à cause du <code class="command">SELECT</code>.
  </p><p>
   <span class="application">PL/pgSQL</span> n'accepte pas les commandes pour les
   savepoints (<code class="command">SAVEPOINT</code>/<code class="command">ROLLBACK TO
   SAVEPOINT</code>/<code class="command">RELEASE SAVEPOINT</code>). Les usages
   typiques des savepoints peuvent être remplacés par des blocs d'exception
   (voir <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-ERROR-TRAPPING" title="41.6.8. Récupérer les erreurs">Section 41.6.8</a>). Dans les faits, un bloc
   aves des gestionnaires d'exception forme une sous-transaction, ce qui signifie
   que les transactions ne peuvent pas être terminées à l'intérieur d'un tel
   bloc.
  </p><p>
   Des considérations spéciales s'appliquent aux boucles de curseur.
   Considérez cet exemple :
   </p></div>

```sql
CREATE PROCEDURE transaction_test2()
LANGUAGE plpgsql
AS $$
DECLARE
    r RECORD;
BEGIN
    FOR r IN SELECT * FROM test2 ORDER BY x LOOP
        INSERT INTO test1 (a) VALUES (r.x);
        COMMIT;
    END LOOP;
END;
$$;

CALL transaction_test2();
   
```

<div class="pgContent"><p>
   Habituellement, les curseurs sont automatiquement fermés au moment de la
   validation de la transaction. Néanmoins, un curseur créé dans une boucle
   comme celle-ci est automatiquement converti en un curseur maintenable par
   le premier <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code>. Ceci
   signifie que le curseur est complètement évalué au premier
   <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code> plutôt que ligne
   par ligne. Le curseur est toujours automatiquement supprimé après la
   boucle, donc c'est pratiquement invisible pour l'utilisateur. Mais il faut
   garder en tête que tout verrou de table ou de ligne pris par le curseur
   n'existera plus après le premier <code class="command">COMMIT</code> ou
   <code class="command">ROLLBACK</code>.
  </p><p>
   Les commandes de transaction ne sont pas autorisées dans les boucles de
   curseur exécutés par des commandes qui ne sont pas en lecture seule (par
   exemple <code class="command">UPDATE ... RETURNING</code>).
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql-cursors.html" title="41.7. Curseurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.7. Curseurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-transactions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-errors-and-messages.html" title="41.9. Erreurs et messages">41.9. Erreurs et messages <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/plpgsql-transactions.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
