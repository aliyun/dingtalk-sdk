// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryDingTalkAoneDeviceStatusResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryDingTalkAoneDeviceStatusResponseBody body;

    public static QueryDingTalkAoneDeviceStatusResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryDingTalkAoneDeviceStatusResponse self = new QueryDingTalkAoneDeviceStatusResponse();
        return TeaModel.build(map, self);
    }

    public QueryDingTalkAoneDeviceStatusResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryDingTalkAoneDeviceStatusResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryDingTalkAoneDeviceStatusResponse setBody(QueryDingTalkAoneDeviceStatusResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryDingTalkAoneDeviceStatusResponseBody getBody() {
        return this.body;
    }

}
