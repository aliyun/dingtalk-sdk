<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models;

use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactBenefitUsageResponseBody\contacts;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactBenefitUsageResponseBody\enterpriseAccounts;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactBenefitUsageResponseBody\seniorModeMembers;
use AlibabaCloud\Tea\Model;

class GetContactBenefitUsageResponseBody extends Model
{
    /**
     * @var contacts
     */
    public $contacts;

    /**
     * @var enterpriseAccounts
     */
    public $enterpriseAccounts;

    /**
     * @var seniorModeMembers
     */
    public $seniorModeMembers;
    protected $_name = [
        'contacts' => 'contacts',
        'enterpriseAccounts' => 'enterpriseAccounts',
        'seniorModeMembers' => 'seniorModeMembers',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->contacts) {
            $res['contacts'] = null !== $this->contacts ? $this->contacts->toMap() : null;
        }
        if (null !== $this->enterpriseAccounts) {
            $res['enterpriseAccounts'] = null !== $this->enterpriseAccounts ? $this->enterpriseAccounts->toMap() : null;
        }
        if (null !== $this->seniorModeMembers) {
            $res['seniorModeMembers'] = null !== $this->seniorModeMembers ? $this->seniorModeMembers->toMap() : null;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return GetContactBenefitUsageResponseBody
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['contacts'])) {
            $model->contacts = contacts::fromMap($map['contacts']);
        }
        if (isset($map['enterpriseAccounts'])) {
            $model->enterpriseAccounts = enterpriseAccounts::fromMap($map['enterpriseAccounts']);
        }
        if (isset($map['seniorModeMembers'])) {
            $model->seniorModeMembers = seniorModeMembers::fromMap($map['seniorModeMembers']);
        }

        return $model;
    }
}
