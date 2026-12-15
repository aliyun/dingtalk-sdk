// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryDingTalkAoneDeviceStatusResponseBody extends TeaModel {
    @NameInMap("status")
    public Integer status;

    public static QueryDingTalkAoneDeviceStatusResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryDingTalkAoneDeviceStatusResponseBody self = new QueryDingTalkAoneDeviceStatusResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryDingTalkAoneDeviceStatusResponseBody setStatus(Integer status) {
        this.status = status;
        return this;
    }
    public Integer getStatus() {
        return this.status;
    }

}
