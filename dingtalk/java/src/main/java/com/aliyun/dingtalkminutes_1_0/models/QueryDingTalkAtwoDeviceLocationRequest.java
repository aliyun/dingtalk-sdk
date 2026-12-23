// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryDingTalkAtwoDeviceLocationRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("sn")
    public String sn;

    public static QueryDingTalkAtwoDeviceLocationRequest build(java.util.Map<String, ?> map) throws Exception {
        QueryDingTalkAtwoDeviceLocationRequest self = new QueryDingTalkAtwoDeviceLocationRequest();
        return TeaModel.build(map, self);
    }

    public QueryDingTalkAtwoDeviceLocationRequest setSn(String sn) {
        this.sn = sn;
        return this;
    }
    public String getSn() {
        return this.sn;
    }

}
