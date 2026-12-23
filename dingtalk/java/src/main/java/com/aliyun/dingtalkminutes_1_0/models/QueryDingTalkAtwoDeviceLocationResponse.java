// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryDingTalkAtwoDeviceLocationResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryDingTalkAtwoDeviceLocationResponseBody body;

    public static QueryDingTalkAtwoDeviceLocationResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryDingTalkAtwoDeviceLocationResponse self = new QueryDingTalkAtwoDeviceLocationResponse();
        return TeaModel.build(map, self);
    }

    public QueryDingTalkAtwoDeviceLocationResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryDingTalkAtwoDeviceLocationResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryDingTalkAtwoDeviceLocationResponse setBody(QueryDingTalkAtwoDeviceLocationResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryDingTalkAtwoDeviceLocationResponseBody getBody() {
        return this.body;
    }

}
