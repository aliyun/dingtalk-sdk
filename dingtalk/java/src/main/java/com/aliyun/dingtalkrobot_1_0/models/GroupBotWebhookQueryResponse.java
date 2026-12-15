// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkrobot_1_0.models;

import com.aliyun.tea.*;

public class GroupBotWebhookQueryResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GroupBotWebhookQueryResponseBody body;

    public static GroupBotWebhookQueryResponse build(java.util.Map<String, ?> map) throws Exception {
        GroupBotWebhookQueryResponse self = new GroupBotWebhookQueryResponse();
        return TeaModel.build(map, self);
    }

    public GroupBotWebhookQueryResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GroupBotWebhookQueryResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GroupBotWebhookQueryResponse setBody(GroupBotWebhookQueryResponseBody body) {
        this.body = body;
        return this;
    }
    public GroupBotWebhookQueryResponseBody getBody() {
        return this.body;
    }

}
