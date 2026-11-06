// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class DeleteKanjianTaskResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public DeleteKanjianTaskResponseBodyResult Result { get; set; }
        public class DeleteKanjianTaskResponseBodyResult : TeaModel {
            [NameInMap("success")]
            [Validation(Required=false)]
            public bool? Success { get; set; }

        }

    }

}
