# Preparing proof inputs

## Include the Git history the check reads

If the check uses Git to find tracked files, tags or history, push a bundle of the tested commit. Make it from the clean checkout and place it in the payload directory you will push. Record the SHA alongside the bundle so you can check the checkout on the machine.

```sh
git bundle create "$payload/source.bundle" HEAD --tags
git rev-parse HEAD > "$payload/tested-commit"
```

On the machine, from the directory containing those files, restore the commit and the tags, then verify the checked-out commit before running the check. Its SHA identifies the tracked tree the check will use.

```sh
git init source &&
  git -C source fetch ../source.bundle HEAD 'refs/tags/*:refs/tags/*' &&
  git -C source checkout --detach "$(cat tested-commit)" &&
  test "$(git -C source rev-parse HEAD)" = "$(cat tested-commit)"
```

## Check where setup installs tools

When setup installs a tool, choose its install destination or read the destination from the install result. Put its executable directory on `PATH` and confirm the check's shell resolves the tool there. The location of a tool already on the image does not tell you where its installer writes new executables.
