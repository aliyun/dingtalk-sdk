// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class ListA1IndustryUserDevicesResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public ListA1IndustryUserDevicesResponseBodyResult Result { get; set; }
        public class ListA1IndustryUserDevicesResponseBodyResult : TeaModel {
            [NameInMap("items")]
            [Validation(Required=false)]
            public List<ListA1IndustryUserDevicesResponseBodyResultItems> Items { get; set; }
            public class ListA1IndustryUserDevicesResponseBodyResultItems : TeaModel {
                [NameInMap("deviceModel")]
                [Validation(Required=false)]
                public string DeviceModel { get; set; }

                [NameInMap("sn")]
                [Validation(Required=false)]
                public string Sn { get; set; }

            }

            [NameInMap("nextToken")]
            [Validation(Required=false)]
            public string NextToken { get; set; }

        }

    }

}
