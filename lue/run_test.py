import lue
import lue.data_model as ldm
import lue.framework as lfr
import lue.framework_x as lfrx
import lue.pcraster as lpr
import lue.qa.scalability.instrument as lqi


print(f"lue version: {lue.lue_version}")
print(f"git hash:    {lue.git_short_sha1}")


assert ldm.SpaceDomain
assert lfr.log
assert lqi.ArrayExperiment
